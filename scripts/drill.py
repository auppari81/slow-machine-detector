"""Run the detector against a staged incident from selected public job records."""

import json
import sys
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import detector

FIXTURE = Path(__file__).resolve().parents[1] / "tests" / "fixtures" / "drill.json"


class DrillFailure(Exception):
    pass


def check(condition, message):
    if not condition:
        raise DrillFailure(message)


class FixtureAPI:
    """Expose selected runs in batches. Only the transport and clock are simulated."""

    def __init__(self):
        self.runs = {}
        self.incomplete = None

    def publish(self, batch):
        self.runs.update((item["run"]["id"], item) for item in batch)

    def fetch(self, path):
        url = urlsplit(path)
        query = parse_qs(url.query)
        if url.path.endswith("/workflows/multi_arch_ci.yml/runs"):
            day = query["created"][0]
            items = [r["run"] for r in self.runs.values() if r["run"]["created_at"][:10] == day]
            key, total = "workflow_runs", len(items)
        elif url.path.endswith("/jobs"):
            run_id = int(url.path.split("/runs/")[1].split("/")[0])
            items = self.runs[run_id]["jobs"]
            key, total = "jobs", len(items) + int(run_id == self.incomplete)
        else:
            raise DrillFailure(f"Unexpected API request: {url.path}")
        page, size = int(query["page"][0]), int(query["per_page"][0])
        return {key: items[(page - 1) * size:page * size], "total_count": total}


def exercise(directory):
    fixture = json.loads(FIXTURE.read_text())
    host = fixture["machine"]
    api = FixtureAPI()
    state, out = directory / "state", directory / "out"
    alert = out / "alert.md"

    def poll(batch):
        api.publish(batch)
        completed = max(job["completed_at"] for item in api.runs.values() for job in item["jobs"])
        with patch.object(detector, "now", return_value=datetime.fromisoformat(completed)):
            detector.run(state, out, api.fetch)

    def flags():
        return json.loads((state / "status.json").read_text())

    def saved_state():
        return {p.name: p.read_bytes() for p in state.iterdir() if p.is_file()}

    print(f"Offline drill for {host}. Selected public job timings, staged polls and API failure.")
    poll(fixture["baseline"])
    check(not flags() and not alert.exists(), "The baseline unexpectedly opened an alert")
    print("PASS  Baseline checks produced no alert.")

    poll(fixture["incident"])
    check(flags() == [host] and alert.exists(), "Slow checks did not open an alert")
    evidence = fixture["incident"][-1]
    url = (f"https://github.com/{detector.REPO}/actions/runs/{evidence['run']['id']}"
           f"/job/{evidence['jobs'][0]['id']}")
    check(url in alert.read_text(), "The alert is missing the triggering job link")
    print(f"PASS  Slow checks opened an alert with job evidence: {url}")

    poll([])
    check(flags() == [host] and not alert.exists(), "An unchanged poll lost or repeated the incident")
    print("PASS  Repeat poll kept the flag and produced no duplicate alert.")

    snapshot = saved_state()
    api.incomplete = fixture["recovery"][-1]["run"]["id"]
    try:
        poll(fixture["recovery"])
    except detector.DetectorError as error:
        check("incomplete" in str(error).lower(), f"Unexpected detector failure: {error}")
    else:
        raise DrillFailure("The collector accepted an incomplete job list")
    check(saved_state() == snapshot, "The failed poll changed persisted detector state")
    print("PASS  Incomplete API response failed the poll. History, flags and checkpoint stayed intact.")

    api.incomplete = None
    poll([])
    check(not flags() and not alert.exists(), "Fresh checks did not clear the incident")
    check(f"Recovered: {host}" in (out / "status.md").read_text(), "Recovery missing from operator status")
    print(f"PASS  Retried the same runs successfully. Status reports {host} recovered.")


def main():
    with TemporaryDirectory(prefix="detector-drill-") as tmp:
        try:
            exercise(Path(tmp))
        except (detector.DetectorError, DrillFailure) as error:
            print(f"FAIL  {error}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
