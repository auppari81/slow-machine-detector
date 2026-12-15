"""Detect slow Windows CI machines from public GitHub Actions job metadata."""

import argparse
import json
import os
import re
import sys
import time
from bisect import bisect_left
from collections import Counter, defaultdict
from datetime import UTC, datetime, timedelta
from http.client import IncompleteRead
from itertools import groupby
from operator import itemgetter
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from scripts.github_pages import BadGateway, DetectorError, pages, run_jobs

REPO = "ROCm/TheRock"
WORKFLOW = "multi_arch_ci.yml"
LABEL = "windows-gfx1151-gpu-rocm"
STEP = "Driver / GPU sanity check"
RULE = {"window": 5, "threshold_s": 2, "min_jobs": 2}  # Frozen rule values.
ISSUE_FILED = "2026-12-10T11:35:03Z"
STALE_HOURS = 48
KEEP_DAYS = 30
# Old runner name -> its replacement. These runners were renamed on 12/11 (confirmed by Achi 12/15).
# ISSUE_SLOW below keeps the old names on purpose: replays score history under the names it used.
RETIRED = {
    "wsh8": "wshsh8",
    "wshshark-strixhalo-2": "wshsh2",
    "wshshark-strixhalo-6": "wshsh6",
    "wshshark-strixhalo-11": "wshsh11",
    "wshshark-strixhalo-14": "wshsh14",
    "wshshark-strixhalo-15": "wshsh15",
    "wshshark-strixhalo-16": "wshsh16",
}
ISSUE_SLOW = {
    "wsh8", "wshsh3", "wshsh4", "wshshark-strixhalo-2", "wshshark-strixhalo-5",
    "wshshark-strixhalo-6", "wshshark-strixhalo-11", "wshshark-strixhalo-14",
    "wshshark-strixhalo-15", "wshshark-strixhalo-16", "wshctr-halobox-b48-05",
    "wshctr-halo-b46-08",
}
ISSUE_HEALTHY = {"CS-RORDMZ-DT218", "CS-RORDMZ-DT240", "CS-RORDMZ-DT242", "CS-RORDMZ-DT244"}
WINDOWS = ("before 12/10 (real test)", "12/10 (rule picked from this day)", "after 12/10")
API = f"/repos/{REPO}/actions"


def now():
    return datetime.now(UTC)


def stamp(value):
    return value.isoformat(timespec="seconds").replace("+00:00", "Z")


def machine(runner_name):
    if runner_name is None:
        return None
    return re.sub(r"(?:-gfx[a-zA-Z0-9]+)?-g\d-[a-fA-F0-9]{6}$", "", runner_name)


def job_records(jobs, run_id):
    records = []
    labeled = named = 0
    for job in jobs:
        if LABEL not in (job.get("labels") or []) or not job.get("steps"):
            continue  # no steps: cancelled before it started
        labeled += 1
        step = next((s for s in job.get("steps") or [] if s["name"] == STEP), None)
        if step is None:
            continue
        named += 1
        if (not job.get("runner_name") or not job.get("completed_at")
                or step.get("conclusion") not in ("success", "failure")
                or not step.get("started_at") or not step.get("completed_at")):
            continue
        elapsed = datetime.fromisoformat(step["completed_at"]) - datetime.fromisoformat(step["started_at"])
        record = {"job_id": job["id"], "run_id": run_id, "attempt": job.get("run_attempt") or 1,
                  "machine": machine(job["runner_name"]), "completed_at": job["completed_at"],
                  "step_s": int(elapsed.total_seconds()), "conclusion": job["conclusion"]}
        if job.get("started_at"):
            record["started_at"] = job["started_at"]
        records.append(record)
    if labeled and not named:
        raise DetectorError(f"step '{STEP}' not found in {labeled} windows-gfx1151 jobs: renamed?")
    if labeled > len(records):
        print(f"Run {run_id}: skipped {labeled - len(records)} of {labeled} labeled jobs", file=sys.stderr)
    return records


def flag_rule(durations):
    """Achi writes this. durations: one machine's sanity-step seconds, oldest first.
    Return True when there are at least RULE["min_jobs"] durations and the median
    (statistics.median: mean of the middle two for an even count) of the last
    RULE["window"] of them is RULE["threshold_s"] or more."""
    if len(durations) < RULE["min_jobs"]: return False
    recent = durations[-RULE["window"]:]
    return median(recent) >= RULE["threshold_s"]


def ordered(records, audit=None):
    """Count a timed execution once even when later attempts give it new job IDs."""
    by_id = {}
    repeats = 0
    for row in records:
        repeats += row["job_id"] in by_id
        by_id[row["job_id"]] = row

    # Keep the earliest attempt's evidence. Pair copies one-for-one so two
    # simultaneous jobs in the same attempt can never erase each other.
    occurrences = Counter()
    unique = {}
    for row in sorted(by_id.values(), key=lambda r: (r.get("attempt") or 0, r["job_id"])):
        start = row.get("started_at")
        if not start or start >= row["completed_at"] or not row.get("attempt") or not row.get("run_id"):
            unique[row["job_id"]] = row
            continue
        execution = (row["run_id"], row["machine"], start, row["completed_at"],
                     row["step_s"], row["conclusion"])
        key = (execution, row["attempt"])
        occurrences[key] += 1
        unique.setdefault((execution, occurrences[key]), row)
    if audit is not None:
        audit.update(repeated_ids=repeats, rerun_copies=len(by_id) - len(unique))
    return sorted(unique.values(), key=lambda r: (r["completed_at"], r["job_id"]))


def by_machine(records):
    groups = defaultdict(list)
    for record in records:
        groups[record["machine"]].append(record)
    return groups


def evaluate(records):
    status = {}
    for host, jobs in by_machine(ordered(records)).items():
        durations = [j["step_s"] for j in jobs]
        tail = jobs[-RULE["window"]:]
        status[host] = {"jobs": len(jobs), "median_s": median(durations[-RULE["window"]:]),
                            "flagged": flag_rule(durations), "last_seen": jobs[-1]["completed_at"],
                            "failures": sum(j["conclusion"] == "failure" for j in tail)}
    return status


def table(headers, rows):
    return "\n".join("| " + " | ".join(map(str, row)) + " |"
                     for row in (headers, ["---"] * len(headers), *rows))


def flag_before_start(job, changes):
    start = job.get("started_at")
    if not start or start > job["completed_at"]:
        return "unknown"
    # Same-second finishes cannot establish that the flag already existed.
    index = bisect_left(changes, start, key=itemgetter(0))
    return "flagged" if index and changes[index - 1][1] else "not_flagged"


def failure_rates(groups):
    rates = {}
    for state, jobs in groups.items():
        failures = sum(j["conclusion"] == "failure" for j in jobs)
        rates[state] = {"jobs": len(jobs), "failures": failures,
                        "percent": round(100 * failures / len(jobs), 2) if jobs else None}
    return rates


def replay(records, out_dir=Path("out"), skipped_runs=0, archive=None):
    histories = defaultdict(list)  # full history, as in evaluate()
    changes = defaultdict(list)  # Per-host (completion time, flag state) in time order.
    events, active, windows = [], {}, {}
    leads = {host: {"first_flag": None, "hours_before": None} for host in sorted(ISSUE_SLOW)}
    issue_day = ISSUE_FILED[:10]
    periods = {title: [] for title in WINDOWS[:2]}
    deduplication = {}
    for r in ordered(records, deduplication):
        day = r["completed_at"][:10]
        if day < issue_day:
            periods[WINDOWS[0]].append(r)
        elif day == issue_day:
            periods[WINDOWS[1]].append(r)
        else:
            periods.setdefault(WINDOWS[2], []).append(r)
    for title, period in periods.items():
        seen, flagged = set(), set()
        at_completion = {"flagged": [], "not_flagged": []}
        at_start = {"flagged": [], "not_flagged": [], "unknown": []}
        for at, simultaneous in groupby(period, key=lambda r: r["completed_at"]):
            for host, jobs in by_machine(simultaneous).items():
                seen.add(host)
                # Jobs finishing together share the same prior flag state.
                was_flagged = host in active
                at_completion["flagged" if was_flagged else "not_flagged"].extend(jobs)
                histories[host].extend(j["step_s"] for j in jobs)
                is_flagged = flag_rule(histories[host])
                if was_flagged or is_flagged:
                    flagged.add(host)
                if is_flagged != was_flagged:
                    changes[host].append((at, is_flagged))
                if is_flagged and not was_flagged:
                    if host in leads and leads[host]["first_flag"] is None:
                        lead = datetime.fromisoformat(ISSUE_FILED) - datetime.fromisoformat(at)
                        leads[host] = {"first_flag": at, "hours_before": lead.total_seconds() / 3600}
                    active[host] = {"machine": host, "flagged_at": at, "unflagged_at": None}
                    events.append(active[host])
                elif was_flagged and not is_flagged:
                    active.pop(host)["unflagged_at"] = at
        for job in period:
            state = flag_before_start(job, changes[job["machine"]])
            at_start[state].append(job)
        coverage = {"jobs": len(period), "machines": len(seen),
                    "known_slow_seen": len(seen & ISSUE_SLOW), "known_healthy_seen": len(seen & ISSUE_HEALTHY),
                    "first_completion": period[0]["completed_at"] if period else None,
                    "last_completion": period[-1]["completed_at"] if period else None}
        windows[title] = {"catches": sorted(flagged & ISSUE_SLOW),
                              "misses": sorted((seen & ISSUE_SLOW) - flagged),
                              "false_alarms": sorted(flagged & ISSUE_HEALTHY),
                              "unlisted": sorted(flagged - ISSUE_SLOW - ISSUE_HEALTHY), "coverage": coverage,
                              "outcomes": failure_rates(at_completion), "outcomes_at_start": failure_rates(at_start)}
    result = {"windows": windows, "events": events, "lead_times": leads, "skipped_runs": skipped_runs,
              "deduplication": deduplication}
    if archive is not None:
        result["archive"] = archive
    save_files(Path(out_dir), {"replay.md": replay_markdown(result),
                               "replay.json": json.dumps(result, indent=2) + "\n"})
    return result


def replay_markdown(result):
    counts = result["deduplication"]
    report = ["# Replay", f"Runs skipped because the step was missing: {result['skipped_runs']}",
              (f"Timed rows removed across all windows: {counts['repeated_ids']:,} repeated job IDs "
               f"and {counts['rerun_copies']:,} rerun copies with different IDs."),
              ("Jobs are grouped by completion date (UTC). Failure rates use the flag state "
               "strictly before each job started. Replay assumes each completed job was immediately "
               "visible. The live detector polls completed workflows every two hours, so an actual "
               "alert can arrive later or a flag can clear between polls.")]
    if "archive" in result:
        audit = result["archive"]
        count = len(audit["runs_with_repeated_job_ids"])
        report.append(f"Archive audit: {audit['run_files']:,} run files, {count:,} with repeated job IDs "
                      f"({audit['repeated_rows']:,} extra rows across all saved jobs).")
        if count:
            report.append("This replay excludes each affected run in full." if audit["exclude_overlaps"] else
                          "This replay retains the affected runs and counts each timed job once. "
                          "Missing jobs cannot be reconstructed from these files.")
    for title, window in result["windows"].items():
        coverage = window["coverage"]
        if not coverage["jobs"]:
            report += [f"## {title}", "No data in this window. This is not a test."]
            continue
        labels = {"catches": "Catches", "misses": "Misses", "false_alarms": "False alarms",
                  "unlisted": "Unlisted (needs a human look)"}
        report += [f"## {title}",
                   (f"{coverage['jobs']:,} timed jobs on {coverage['machines']} machines, "
                    f"{coverage['first_completion']} to {coverage['last_completion']}. "
                    f"Observed {coverage['known_slow_seen']} of {len(ISSUE_SLOW)} issue-listed slow machines "
                    f"and {coverage['known_healthy_seen']} of {len(ISSUE_HEALTHY)} listed healthy machines."),
                   table(["Result", "Count", "Machines"], [
            (label, len(window[k]), ", ".join(window[k]) or "—") for k, label in labels.items()])]
        states = {"flagged": "Flagged", "not_flagged": "Unflagged", "unknown": "Unknown start time"}
        report.append(table(["Flag state before job start", "Failed jobs", "Timed jobs", "Failure rate"], [
            (states[key], c["failures"], c["jobs"], f"{c['percent']:g}%" if c["jobs"] else "—")
            for key, c in window["outcomes_at_start"].items()]))
    events = [(e["machine"], e["flagged_at"], e["unflagged_at"] or "—") for e in result["events"]]
    leads = [(host, v["first_flag"] or "—", lead_text(v["hours_before"]))
             for host, v in result["lead_times"].items()]
    report += ["## Flag events", table(["Machine", "Flagged at (UTC)", "Recovered at (UTC)"], events),
               "## Lead time", table(["Issue-slow machine", "First flag (UTC)", "Hours before issue"], leads)]
    return "\n\n".join(report) + "\n"


def lead_text(hours):
    if hours is None:
        return "—"
    return f"{hours:.2f}" if hours >= 0 else f"{-hours:.2f} h after"


def http_fetch(path):
    headers = {"Accept": "application/vnd.github+json"}
    token = os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = Request("https://api.github.com" + path, headers=headers)
    for attempt in range(4):
        try:
            with urlopen(request, timeout=30) as response:
                return json.load(response)
        except HTTPError as exc:
            exc.close()
            if exc.code in (403, 429) and exc.headers.get("x-ratelimit-remaining") == "0":
                reset = exc.headers.get("x-ratelimit-reset", "unknown")
                if reset.isdigit():
                    reset = stamp(datetime.fromtimestamp(int(reset), UTC))
                raise DetectorError(f"HTTP {exc.code} {path}: rate limit resets at {reset}") from exc
            if exc.code not in (500, 502, 503, 504) or attempt == 3:
                error = BadGateway if exc.code == 502 else DetectorError
                raise error(f"HTTP {exc.code} {path}") from exc
        except (TimeoutError, URLError) as exc:
            if attempt == 3 or not isinstance(getattr(exc, "reason", exc), TimeoutError):
                raise DetectorError(f"{path}: {exc}") from exc
        except (IncompleteRead, ConnectionError) as exc:  # connection dropped mid-response (first live run, 12/12)
            if attempt == 3:  # same big page kept dropping (12/13): BadGateway makes pages() retry at 25 per page
                raise BadGateway(f"{path}: {exc!r}") from exc
        time.sleep(2**attempt)


def fetch_new(fetch, state):
    current = now()
    last = state.get("last_success")
    start = datetime.fromisoformat(last).date() - timedelta(days=1) if last else current.date() - timedelta(days=1)
    # shortcut: re-runs of runs older than the window are missed; widen the window if that matters
    seen = state.get("seen", {}).copy()
    records = []
    runs = []
    while start <= current.date():  # GitHub caps filtered run searches at 1,000 results.
        path = f"{API}/workflows/{WORKFLOW}/runs?status=completed&created={start}"
        runs.extend(pages(fetch, path, "workflow_runs"))
        start += timedelta(days=1)
    for run in runs:
        key = f"{run['id']}:{run['run_attempt']}"
        if key in seen:
            continue
        jobs = run_jobs(fetch, f"{API}/runs/{run['id']}", run["run_attempt"])
        records.extend(job_records(jobs, run["id"]))
        seen[key] = run["created_at"]
    cutoff = stamp(current - timedelta(days=3))
    state.update(seen={k: v for k, v in seen.items() if v >= cutoff}, last_success=stamp(current))
    return records


def save_files(directory, files):
    directory.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=directory) as staging:
        tmp = Path(staging)
        replaced = []
        for name, content in files.items():
            (tmp / name).write_text(content, encoding="utf-8")
            original = directory / name
            if original.exists():
                os.link(original, tmp / (name + ".old"))
        try:
            for name in files:
                (tmp / name).replace(directory / name)
                replaced.append(name)
        except OSError:
            for name in reversed(replaced):
                backup = tmp / (name + ".old")
                if backup.exists():
                    backup.replace(directory / name)
                else:
                    (directory / name).unlink()
            raise


def live_window(jobs):
    """Last checks in this host's uninterrupted reporting period, oldest first."""
    window = []
    last_finished = None
    for job in jobs[-RULE["window"]:]:
        finished = datetime.fromisoformat(job["completed_at"])
        if last_finished is not None and finished - last_finished > timedelta(hours=STALE_HOURS):
            window.clear()
        window.append(job)
        last_finished = finished
    return window


def run(state_dir, out_dir, fetch):
    state_dir, out_dir = Path(state_dir), Path(out_dir)
    def saved(name, default):
        path = state_dir / name
        return path.read_text() if path.exists() else default

    checkpoint = json.loads(saved("checkpoint.json", "{}"))
    previous = set(json.loads(saved("status.json", "[]")))
    history = [json.loads(line) for line in saved("history.jsonl", "").splitlines()]
    history.extend(fetch_new(fetch, checkpoint))
    current = now()
    cutoff = stamp(current - timedelta(days=KEEP_DAYS))
    counts = {}
    history = ordered((r for r in history if r["completed_at"] >= cutoff), counts)
    fresh_since = stamp(current - timedelta(hours=STALE_HOURS))
    if not history or history[-1]["completed_at"] < fresh_since:
        raise DetectorError("no windows-gfx1151 sanity-step data in 48 h: label renamed or CI idle?")
    groups = by_machine(history)
    open_incidents = previous.copy()
    rows = []
    retired = []
    for host in groups.keys() | previous:
        jobs = groups[host]
        recent_count = sum(j["completed_at"] >= fresh_since for j in jobs)
        if host in RETIRED and not recent_count:  # a retired name that reports again is judged normally
            open_incidents.discard(host)
            if host in previous:
                retired.append(host)
            continue
        window = live_window(jobs)
        durations = [j["step_s"] for j in window]
        if not recent_count:
            condition = "Stale"
        elif recent_count < RULE["min_jobs"]:
            condition = "Insufficient data"
        elif flag_rule(durations):
            condition = "Flagged"
            open_incidents.add(host)
        else:
            condition = "Clear"
            open_incidents.discard(host)
        rows.append((host, condition, "open" if host in open_incidents else "—",
                     recent_count, f"{median(durations):g}" if durations else "—",
                     sum(j["conclusion"] == "failure" for j in window) if window else "—",
                     jobs[-1]["completed_at"] if jobs else "outside retention"))
    new = sorted(open_incidents - previous)
    retired.sort()
    recovered = sorted(previous - open_incidents - set(retired))
    rows.sort(key=lambda row: (row[2] != "open", row[1] != "Flagged", row[0]))
    conditions = Counter(row[1] for row in rows)
    report = ["# Slow test machine status", f"Generated {stamp(current)}",
              (f"**{conditions['Flagged']} flagged** · {conditions['Clear']} clear · "
               f"{conditions['Stale']} stale · {conditions['Insufficient data']} with insufficient data"),
              (f"**{sum(row[3] for row in rows):,} distinct checks in {STALE_HOURS} h.** "
               f"Latest completion {history[-1]['completed_at']}. "
               f"This poll removed {counts['repeated_ids']:,} repeated job IDs and "
               f"{counts['rerun_copies']:,} rerun copies from combined history."),
              (f"A current assessment needs {RULE['min_jobs']} timed checks in the past {STALE_HOURS} hours. "
               f"A median of at least {RULE['threshold_s']} s flags the machine. The median and failures "
               f"use up to the last {RULE['window']} jobs. A gap over {STALE_HOURS} hours starts a new sample. "
               "An open incident stays open until fresh evidence clears it."),
              table(["Machine", "Condition", "Incident", f"Checks in {STALE_HOURS} h", "Last median (s)",
                     "Failures in sample", "Last seen (UTC)"], rows),
              *(["Retired: " + ", ".join(f"{host} → {RETIRED[host]}" for host in retired)] if retired else []),
              "Recovered: " + (", ".join(recovered) or "none")]
    advice = (f"Open the linked jobs and compare the `{STEP}` step with a recent passing "
              "job on another runner with the same label. Check which step failed before rerunning a job.")
    evidence = {}
    for host, condition, *_ in rows:
        if condition == "Flagged":
            evidence[host] = table(["Job", "Finished (UTC)", "Sanity step (s)", "Job result"], [
                (f"[{r['job_id']}](https://github.com/{REPO}/actions/runs/{r['run_id']}/job/{r['job_id']})",
                 r["completed_at"], r["step_s"], r["conclusion"]) for r in live_window(groups[host])])
    outputs = {}
    if new:
        alert = ["Slow test machine flagged: " + ", ".join(new), advice]
        for host in new:
            alert += [f"## {host}", evidence[host]]
        outputs["alert.md"] = "\n\n".join([*alert, report[-1]]) + "\n"
    if evidence:
        report += ["## Current flag evidence", advice]
        for host, jobs in evidence.items():
            report.append(f"<details>\n<summary>{host}</summary>\n\n{jobs}\n\n</details>")
    outputs["status.md"] = "\n\n".join(report) + "\n"
    # One issue body per machine; line 1 is the issue title the workflow matches on.
    for number, host in enumerate(new, 1):
        outputs[f"issue-{number}.md"] = "\n\n".join([f"Slow test machine flagged: {host}", advice, evidence[host]]) + "\n"
    for stale in out_dir.glob("issue-*.md"):
        stale.unlink()
    save_files(out_dir, outputs)
    if not new:
        (out_dir / "alert.md").unlink(missing_ok=True)
    save_files(state_dir, {"history.jsonl": "".join(json.dumps(r) + "\n" for r in history),
                           "status.json": json.dumps(sorted(open_incidents)) + "\n",
                           "checkpoint.json": json.dumps(checkpoint, indent=2) + "\n"})


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    live = commands.add_parser("run")
    live.add_argument("--state-dir", type=Path, default=Path("state"))
    playback = commands.add_parser("replay")
    playback.add_argument("--data", type=Path, required=True)
    playback.add_argument("--exclude-overlaps", action="store_true",
                          help="omit entire archived runs containing repeated job IDs")
    for command in (live, playback):
        command.add_argument("--out", type=Path, default=Path("out"))
    args = parser.parse_args(argv)
    try:
        if args.command == "run":
            run(args.state_dir, args.out, http_fetch)
        else:
            records, skipped = [], 0
            paths = sorted(args.data.glob("*.json"))
            if not paths:
                raise DetectorError(f"no run files in {args.data}")
            audit = {"run_files": len(paths), "runs_with_repeated_job_ids": [],
                     "repeated_rows": 0, "exclude_overlaps": args.exclude_overlaps}
            for path in paths:
                data = json.loads(path.read_text())
                run_id = data["run"]["id"]
                jobs = data["jobs"]
                repeated = len(jobs) - len({job["id"] for job in jobs})
                if repeated:
                    audit["runs_with_repeated_job_ids"].append(run_id)
                    audit["repeated_rows"] += repeated
                    if args.exclude_overlaps:
                        continue
                try:
                    records.extend(job_records(jobs, run_id))
                except DetectorError as exc:
                    skipped += 1
                    print(f"Run {run_id}: {exc}", file=sys.stderr)
            replay(records, args.out, skipped, audit)
    except DetectorError as exc:
        print(f"::error::{exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
