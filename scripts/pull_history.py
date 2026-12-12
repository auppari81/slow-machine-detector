"""Pull public job metadata for the frozen four-week replay, using the local gh login."""

import argparse
import datetime as dt
import hashlib
import json
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if __package__:
    from .github_pages import (
        BadGateway,
        DetectorError,
        PageError,
        attempt_jobs,
        check_ids,
        pages,
        run_jobs,
    )
else:  # python3 scripts/pull_history.py
    from github_pages import (
        BadGateway,
        DetectorError,
        PageError,
        attempt_jobs,
        check_ids,
        pages,
        run_jobs,
    )

API = "repos/ROCm/TheRock/actions"
OUT = Path(__file__).resolve().parent.parent / "data" / "jobs"
LAST_DAY = dt.date(2026, 12, 10)
DAYS = 29
FLOOR = 1000  # requests left spare: other sessions share this token
JOB_KEYS = ("id", "run_attempt", "name", "runner_name", "labels", "conclusion",
            "created_at", "started_at", "completed_at")
STEP_KEYS = ("name", "conclusion", "started_at", "completed_at")


def api(path):
    for attempt in range(4):
        result = subprocess.run(["gh", "api", path], capture_output=True, text=True, check=False)
        if result.returncode == 0:
            return json.loads(result.stdout)
        if attempt < 3:
            time.sleep(2**attempt)
    error = BadGateway if "HTTP 502" in result.stderr else DetectorError
    raise error(f"{path.split('?')[0]}: {result.stderr.strip()[:200]}")


def wait_for_quota():
    core = api("rate_limit")["resources"]["core"]  # this call is free
    if core["remaining"] < FLOOR:
        pause = max(core["reset"] - time.time(), 0) + 30
        print(f"quota low ({core['remaining']}), sleeping {pause / 60:.0f} min", flush=True)
        time.sleep(pause)


def read_cache(path):
    try:
        raw = path.read_bytes()
        bundle = json.loads(raw)
    except (OSError, ValueError) as exc:
        raise DetectorError(f"{path}: could not read cached JSON ({exc})") from exc
    if (not isinstance(bundle, dict) or not isinstance(bundle.get("run"), dict)
            or str(bundle["run"].get("id")) != path.stem or not isinstance(bundle.get("jobs"), list)):
        raise DetectorError(f"{path}: invalid cached run metadata or jobs list")
    return raw, bundle


def require_known_ids(jobs, known_ids, path):
    missing = known_ids.difference(job["id"] for job in jobs)
    if missing:
        raise PageError(f"{path}: repair omits {len(missing)} previously recorded jobs, including {min(missing)}")


def write_run(out, run, jobs, repair=None, known_ids=None):
    kept = [
        {**{k: j.get(k) for k in JOB_KEYS},
         "steps": [{k: s.get(k) for k in STEP_KEYS} for s in j["steps"]]}
        for j in jobs
        if any(s["name"] in ("Test", "Driver / GPU sanity check") for s in j.get("steps") or [])
    ]
    meta = {k: run.get(k) for k in ("id", "run_attempt", "event", "head_branch", "created_at", "conclusion")}
    bundle = {"run": meta, "jobs": kept}
    if repair:
        require_known_ids(kept, known_ids, out)
        bundle["repair"] = repair
    tmp = out.with_suffix(f".{os.getpid()}.tmp")
    try:
        tmp.write_text(json.dumps(bundle))
        tmp.replace(out)
    finally:
        tmp.unlink(missing_ok=True)


def save_run(run):
    out = OUT / f"{run['id']}.json"
    try:
        if out.exists():
            _, bundle = read_cache(out)
            check_ids(bundle["jobs"], out)
            return 0
        jobs = run_jobs(api, f"{API}/runs/{run['id']}", run.get("run_attempt"))
        write_run(out, run, jobs)
    except DetectorError as error:
        print(f"skipped run {run['id']}: {error}", flush=True)
        return 1
    return 0


def repair_cache(destination, run_id=None):
    if destination.resolve() == OUT.resolve():
        raise DetectorError("--repair-to requires a separate directory from the source archive")
    if run_id is None:
        sources = sorted(OUT.glob("*.json"))
    else:
        source = OUT / f"{run_id}.json"
        if not source.is_file():
            raise DetectorError(f"no cached source run {run_id} at {source}")
        sources = [source]
    if not sources:
        raise DetectorError(f"no run files in {OUT}")
    destination.mkdir(parents=True, exist_ok=True)
    suspect = failed = 0
    for path in sources:
        try:
            raw, bundle = read_cache(path)
        except DetectorError as exc:
            failed += 1
            print(f"skipped invalid cache: {exc}", flush=True)
            continue
        try:
            check_ids(bundle["jobs"], path)
            continue
        except PageError:
            suspect += 1
        target = destination / path.name
        digest = hashlib.sha256(raw).hexdigest()
        known_ids = {job["id"] for job in bundle["jobs"]
                     if isinstance(job, dict) and type(job.get("id")) is int and job["id"] > 0}
        run_id = bundle["run"]["id"]
        run_path = f"{API}/runs/{run_id}"
        try:
            if target.exists():
                _, existing = read_cache(target)
                repair = existing.get("repair")
                if not isinstance(repair, dict) or repair.get("source_sha256") != digest:
                    raise DetectorError(f"{target}: existing file came from a different snapshot")
                check_ids(existing["jobs"], target)
                require_known_ids(existing["jobs"], known_ids, target)
                continue
            wait_for_quota()
            run = api(run_path)  # Legacy caches omit run_attempt; filtered jobs cannot reconstruct it.
            if run.get("id") != run_id or run.get("status") != "completed":
                raise DetectorError(f"{run_path}: expected the original run in completed status")
            jobs = attempt_jobs(api, run_path, run.get("run_attempt"))
            write_run(target, run, jobs, known_ids=known_ids, repair={
                "source_sha256": digest, "fetched_at": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
            })
        except DetectorError as error:
            failed += 1
            print(f"skipped repair for run {run_id}: {error}", flush=True)
    print(f"{len(sources)} source runs checked, {suspect} suspect, {failed} repairs skipped")
    return 1 if failed else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repair-to", type=Path, metavar="DIR",
                        help="write only repaired suspect runs to DIR, preserving the original archive")
    parser.add_argument("--run-id", type=int, metavar="ID", help="limit --repair-to to one cached run")
    args = parser.parse_args()
    if args.run_id is not None and (args.repair_to is None or args.run_id < 1):
        parser.error("--run-id requires --repair-to and a positive run ID")
    if args.repair_to:
        return repair_cache(args.repair_to, args.run_id)
    OUT.mkdir(parents=True, exist_ok=True)
    skipped = 0
    with ThreadPoolExecutor(8) as pool:
        for back in range(DAYS):  # newest first, so a partial pull is still useful
            day = LAST_DAY - dt.timedelta(days=back)
            wait_for_quota()
            runs = pages(api, f"{API}/workflows/multi_arch_ci.yml/runs?status=completed&created={day}",
                         "workflow_runs")
            for start in range(0, len(runs), 50):
                wait_for_quota()
                skipped += sum(pool.map(save_run, runs[start:start + 50]))
            print(f"{day}: {len(runs)} runs, {len(list(OUT.glob('*.json')))} saved so far",
                  flush=True)
    print(f"done, {skipped} runs skipped", flush=True)
    return 1 if skipped else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except DetectorError as exc:
        raise SystemExit(str(exc)) from exc
