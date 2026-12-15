import json
import tempfile
import unittest
from datetime import UTC, datetime, timedelta
from pathlib import Path
from unittest.mock import patch

import detector

START = datetime(2026, 12, 11, 12, tzinfo=UTC)


def observation(job_id, hour, seconds, host="runner"):
    return {"job_id": job_id, "run_id": 80, "machine": host, "step_s": seconds,
            "completed_at": detector.stamp(START + timedelta(hours=hour)),
            "conclusion": "success", "attempt": 1}


class HostHealthTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.state = Path(tmp.name) / "state"
        self.out = Path(tmp.name) / "out"

    def poll(self, hour, *jobs):
        with patch("detector.now", return_value=START + timedelta(hours=hour)), \
                patch("detector.fetch_new", return_value=jobs):
            detector.run(self.state, self.out, None)
        return (self.out / "status.md").read_text()

    def test_issue_20_copies_in_saved_history_cannot_trigger_an_alert(self):
        # One two-second check appeared under four IDs, followed by two copies of a zero.
        def check(job_id, attempt, hour, seconds):
            return dict(observation(job_id, hour, seconds, "CS-RORDMZ-DT244"),
                        started_at=detector.stamp(START + timedelta(hours=hour, minutes=-5)),
                        attempt=attempt)

        previous = [check(1, 2, -3, 0), *(check(i, i, -2, 2) for i in range(3, 7))]
        self.state.mkdir()
        history = self.state / "history.jsonl"
        history.write_text("".join(json.dumps(row) + "\n" for row in previous))
        report = self.poll(0, check(7, 5, -1, 0), check(8, 6, -1, 0))
        self.assertIn("| CS-RORDMZ-DT244 | Clear | — | 3 | 0 |", report)
        self.assertIn("4 rerun copies", report)
        self.assertFalse(list(self.out.glob("issue-*.md")))
        saved = history.read_text()
        self.assertEqual([json.loads(row)["job_id"] for row in saved.splitlines()], [1, 3, 7])
        report = self.poll(1, *reversed(previous))
        self.assertEqual(history.read_text(), saved)
        self.assertFalse((self.out / "alert.md").exists())

    def test_copies_cannot_supply_second_check_but_real_retry_can(self):
        first = dict(observation(10, -1, 9), started_at="2026-12-11T10:55:00Z")
        copy = dict(first, job_id=11, attempt=2)
        report = self.poll(0, copy, first)
        self.assertIn("| runner | Insufficient data | — | 1 |", report)
        retry = dict(observation(12, 1, 9), started_at="2026-12-11T12:55:00Z",
                     attempt=2, conclusion="failure")
        report = self.poll(1, retry)
        self.assertIn("| runner | Flagged | open | 2 | 9 | 1 |", report)
        for text in (report, (self.out / "issue-1.md").read_text()):
            self.assertIn("/job/10)", text)
            self.assertIn("/job/12)", text)
            self.assertNotIn("/job/11)", text)
            self.assertIn("failure", text)
        self.assertIn("/job/12)", self.poll(2))
        self.assertFalse(list(self.out.glob("issue-*.md")))

    def test_silent_and_under_sampled_hosts_are_indeterminate(self):
        report = self.poll(0, observation(1, -50, 8), observation(2, -49, 8),
                           observation(3, -1, 0, "new-runner"))
        self.assertIn("| runner | Stale | — | 0 |", report)
        self.assertIn("| new-runner | Insufficient data | — | 1 |", report)
        self.assertFalse((self.out / "alert.md").exists())

    def test_open_incident_survives_silence_retention_and_return(self):
        self.poll(0, observation(1, -2, 8), observation(2, 0, 8))
        alert = self.out / "alert.md"
        self.assertTrue(alert.exists())
        report = self.poll(48, observation(3, 48, 0, "active-runner"))
        self.assertIn("| runner | Insufficient data | open | 1 |", report)
        report = self.poll(49, observation(4, 49, 0, "active-runner"))
        self.assertIn("| runner | Stale | open | 0 |", report)
        self.assertIn("Recovered: none", report)

        later = 31 * 24
        report = self.poll(later, observation(5, later, 0, "active-runner"))
        self.assertIn("| runner | Stale | open | 0 | — | — | outside retention |", report)
        self.assertEqual(json.loads((self.state / "status.json").read_text()), ["runner"])
        self.assertFalse(alert.exists())
        report = self.poll(later + 1, observation(6, later + 1, 8))
        self.assertIn("| runner | Insufficient data | open | 1 |", report)
        report = self.poll(later + 2, observation(7, later + 2, 8))
        self.assertIn("| runner | Flagged | open | 2 |", report)
        self.assertFalse(alert.exists())

        report = self.poll(later + 52, observation(8, later + 52, 0))
        self.assertIn("| runner | Insufficient data | open | 1 |", report)
        report = self.poll(later + 53, observation(9, later + 53, 1))
        self.assertIn("| runner | Clear | — | 2 | 0.5 |", report)
        self.assertIn("Recovered: runner", report)
        self.assertEqual(json.loads((self.state / "status.json").read_text()), [])

    def test_uninterrupted_runner_keeps_last_five_available_checks(self):
        rows = [observation(i, hour, seconds) for i, (hour, seconds) in enumerate(
            [(-68, 8), (-51, 8), (-34, 8), (-17, 0), (0, 0)], start=1)]
        report = self.poll(0, *rows)
        self.assertIn("| runner | Flagged | open | 3 | 8 |", report)
        alert = (self.out / "alert.md").read_text()
        for row in rows:
            self.assertIn(f"/job/{row['job_id']}", alert)

    def test_alert_evidence_starts_over_after_gap(self):
        report = self.poll(0, observation(1, -52, 0), observation(2, -1, 8), observation(3, 0, 8))
        self.assertIn("| runner | Flagged | open | 2 | 8 |", report)
        alert = (self.out / "alert.md").read_text()
        self.assertNotIn("/job/1)", alert)
        self.assertIn("/job/2)", alert)
        self.assertIn("/job/3)", alert)

    def test_one_issue_body_per_newly_flagged_machine(self):
        self.poll(0, observation(1, -1, 8), observation(2, 0, 8),
                  observation(3, -1, 9, "other"), observation(4, 0, 9, "other"))
        bodies = sorted(path.read_text() for path in self.out.glob("issue-*.md"))
        self.assertEqual([body.splitlines()[0] for body in bodies],
                         ["Slow test machine flagged: other", "Slow test machine flagged: runner"])
        self.assertIn("/job/3)", bodies[0])
        self.assertNotIn("/job/1)", bodies[0])
        self.poll(1, observation(5, 1, 8))
        self.assertEqual(list(self.out.glob("issue-*.md")), [])  # still open: no new body
        report = self.poll(2, observation(6, 2, 0), observation(7, 2, 0), observation(11, 2, 0))
        self.assertIn("| runner | Clear |", report)
        self.poll(3, observation(8, 3, 8), observation(9, 3, 8), observation(10, 3, 8))
        self.assertEqual([path.read_text().splitlines()[0] for path in self.out.glob("issue-*.md")],
                         ["Slow test machine flagged: runner"])  # cleared, then flagged again

    def test_retired_runner_leaves_dashboard_and_incidents_once_silent(self):
        self.poll(0, observation(1, -2, 8), observation(2, 0, 8))
        self.assertTrue((self.out / "alert.md").exists())
        with patch.dict(detector.RETIRED, {"runner": "new-runner"}, clear=True):
            report = self.poll(49, observation(3, 49, 0, "new-runner"))
            self.assertNotIn("| runner |", report)
            self.assertIn("| new-runner | Insufficient data | — | 1 |", report)
            self.assertIn("Retired: runner → new-runner", report)
            self.assertIn("Recovered: none", report)
            self.assertEqual(json.loads((self.state / "status.json").read_text()), [])
            report = self.poll(50, observation(4, 50, 0, "new-runner"))
            self.assertNotIn("| runner |", report)
            self.assertNotIn("Retired:", report)  # announced once

    def test_retired_runner_without_an_incident_just_disappears(self):
        with patch.dict(detector.RETIRED, {"runner": "new-runner"}, clear=True):
            report = self.poll(0, observation(1, -50, 0), observation(2, -1, 0, "new-runner"))
        self.assertNotIn("| runner |", report)
        self.assertNotIn("Retired:", report)

    def test_retired_name_that_reports_again_is_judged_like_any_runner(self):
        self.poll(0, observation(1, -2, 8), observation(2, 0, 8))
        with patch.dict(detector.RETIRED, {"runner": "new-runner"}, clear=True):
            report = self.poll(1, observation(3, 1, 8))
        self.assertIn("| runner | Flagged | open | 3 | 8 |", report)
        self.assertNotIn("Retired:", report)
