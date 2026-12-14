import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr
from copy import deepcopy
from datetime import datetime
from http.client import IncompleteRead
from pathlib import Path
from unittest.mock import call, patch
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit

import detector

FIXTURE = Path(__file__).parent / "fixtures" / "run.json"
NOW = datetime.fromisoformat("2026-12-11T12:00:00Z")
PATH = "/repos/ROCm/TheRock/actions/runs/80/jobs"


def fixture():
    return json.loads(FIXTURE.read_text())


def stand_in(durations):
    """Only the latest job's test marker matters."""
    return bool(durations) and durations[-1] == 8


def record(job_id, host, finished, duration, outcome="success"):
    return {"job_id": job_id, "machine": host, "completed_at": finished, "step_s": duration,
                "conclusion": outcome, "run_id": 80, "attempt": 2}


class RecordTests(unittest.TestCase):
    def test_only_copies_across_attempts_collapse(self):
        base = dict(record(10, "host", "2026-12-09T10:05:00Z", 2), started_at="2026-12-09T10:00:00Z")
        rows = [base, base, dict(base, job_id=11), dict(base, job_id=12, attempt=3),
                dict(base, job_id=13, attempt=3), dict(base, job_id=14, attempt=3, run_id=81),
                dict(base, job_id=15, attempt=3, machine="other"),
                dict(base, job_id=16, attempt=3, step_s=3),
                dict(base, job_id=17, attempt=3, conclusion="failure"),
                dict(base, job_id=18, started_at=None), dict(base, job_id=19, attempt=3, started_at=None),
                dict(base, job_id=20, attempt=None), dict(base, job_id=21, run_id=None)]
        expected = [10, 11, 14, 15, 16, 17, 18, 19, 20, 21]
        for batch in (rows, reversed(rows)):
            self.assertEqual([r["job_id"] for r in detector.ordered(batch)], expected)

    def test_observed_job_start_survives_ingestion(self):
        job = fixture()["jobs"][0]
        job["started_at"] = "2026-12-10T20:03:00Z"
        self.assertEqual(detector.job_records([job], 80)[0]["started_at"], job["started_at"])

    def test_runner_names(self):
        cases = {
            "wsh8-gfx1151-g0-071590": "wsh8",
            "wshctr-halo-b46-08-g0-35b3fc": "wshctr-halo-b46-08",
            "wshctr-halobox-b48-05-gfx1151-g0-1c783c": "wshctr-halobox-b48-05",
            "CS-RORDMZ-DT218": "CS-RORDMZ-DT218",
            "host-gfx1151": "host-gfx1151",
            None: None,
        }
        for runner, expected in cases.items():
            with self.subTest(runner=runner):
                self.assertEqual(detector.machine(runner), expected)

    def test_labels_attempt_invalid_steps_and_missing_runner(self):
        job = fixture()["jobs"][0]
        jobs = [job, dict(job, labels=["linux"]), dict(job, runner_name=None)]
        for changes in ({"started_at": None}, {"completed_at": None},
                        {"conclusion": "skipped"}, {"conclusion": None}):
            step = dict(job["steps"][0], **changes)
            jobs.append(dict(job, steps=[step]))
        # The step and job conclusions can differ in either direction.
        jobs.append(dict(job, id=801, conclusion="success",
                         steps=[dict(job["steps"][0], conclusion="failure")]))
        with redirect_stderr(io.StringIO()) as skipped:
            rows = detector.job_records(jobs, 80)
        self.assertRegex(skipped.getvalue(), r"\b5\b")
        self.assertEqual(rows, [record(800, "wsh8", job["completed_at"], 8, "failure"),
                                record(801, "wsh8", job["completed_at"], 8)])

    def test_renamed_step(self):
        job = fixture()["jobs"][0]
        job["steps"][0]["name"] += " v2"
        with self.assertRaisesRegex(detector.DetectorError, "not found in 2 windows-gfx1151 jobs"):
            detector.job_records([job, job, dict(job, labels=[])], 80)
        self.assertEqual(detector.job_records([dict(job, labels=[])], 80), [])

    def test_job_cancelled_before_start_is_skipped(self):
        job = dict(fixture()["jobs"][0], steps=[], runner_name=None, conclusion="cancelled")
        self.assertEqual(detector.job_records([job], 80), [])

    @patch("detector.flag_rule", stand_in)
    def test_evaluate_groups_orders_and_uses_last_five(self):
        rows = [record(i, "wsh8", f"2026-12-10T0{i}:00:00Z", duration, outcome)
                for i, (duration, outcome) in enumerate([
                    (99, "failure"), (1, "success"), (0, "success"),
                    (2, "failure"), (3, "failure"), (8, "success")])]
        other = record(9, "other", rows[-1]["completed_at"], 0)
        summary = detector.evaluate([other, *reversed(rows)])
        self.assertEqual(set(summary), {"wsh8", "other"})
        host = summary["wsh8"]
        self.assertEqual((host["jobs"], host["median_s"], host["failures"]), (6, 2, 2))
        self.assertEqual(host["last_seen"], rows[-1]["completed_at"])
        self.assertTrue(host["flagged"])
        self.assertFalse(summary["other"]["flagged"])


class FlagRuleTests(unittest.TestCase):
    def test_pinned_cases(self):
        for durations, expected in [
            ([], False), ([9], False), ([9, 9], True),
            ([0, 0, 0, 1, 1], False), ([1, 2, 2, 3, 0], True),
            ([1, 2], False), ([1, 3], True), ([0, 0, 0, 9, 9, 9], True),
            ([10, 10, 10, 0, 0, 0, 0, 0], False),
            # Only the last 5 count, however long the history.
            ([9] * 10 + [0] * 5, False), ([0] * 10 + [9] * 3, True),
        ]:
            with self.subTest(durations=durations):
                self.assertIs(detector.flag_rule(durations), expected)


class HttpTests(unittest.TestCase):
    @patch("detector.time.sleep")
    @patch("detector.urlopen")
    def test_404_is_loud(self, opener, sleep):
        opener.side_effect = HTTPError(PATH, 404, "Not found", {}, None)
        with self.assertRaises(detector.DetectorError) as caught:
            detector.http_fetch(PATH)
        self.assertIn("404", str(caught.exception))
        self.assertIn(PATH, str(caught.exception))
        sleep.assert_not_called()

    @patch("detector.time.sleep")
    @patch("detector.urlopen")
    def test_502_twice_then_success(self, opener, sleep):
        error = HTTPError(PATH, 502, "Bad gateway", {}, None)
        opener.side_effect = [error, error, io.BytesIO(b'{"jobs": []}')]
        self.assertEqual(detector.http_fetch(PATH), {"jobs": []})
        self.assertEqual(sleep.call_args_list, [call(1), call(2)])

    @patch("detector.time.sleep")
    @patch("detector.urlopen", side_effect=TimeoutError("timed out"))
    def test_timeout_exhausts_retries(self, opener, sleep):
        with self.assertRaisesRegex(detector.DetectorError, "timed out"):
            detector.http_fetch(PATH)
        self.assertEqual(opener.call_count, 4)
        self.assertEqual(sleep.call_args_list, [call(1), call(2), call(4)])

    @patch("detector.time.sleep")
    @patch("detector.urlopen")
    def test_dropped_connection_is_retried(self, opener, sleep):
        opener.side_effect = [IncompleteRead(b"partial", 100), ConnectionResetError(), io.BytesIO(b'{"jobs": []}')]
        self.assertEqual(detector.http_fetch(PATH), {"jobs": []})
        self.assertEqual(sleep.call_args_list, [call(1), call(2)])

    @patch("detector.time.sleep")
    @patch("detector.urlopen", side_effect=IncompleteRead(b"", 469583))
    def test_persistent_drop_asks_for_smaller_pages(self, opener, sleep):
        with self.assertRaises(detector.BadGateway):
            detector.http_fetch(PATH)
        self.assertEqual(opener.call_count, 4)

    @patch("detector.time.sleep")
    @patch("detector.urlopen")
    def test_rate_limit_stops_immediately(self, opener, sleep):
        reset = "1796990400"
        for code in (403, 429):
            with self.subTest(code=code):
                opener.side_effect = HTTPError(PATH, code, "Rate limit", {
                    "x-ratelimit-remaining": "0", "x-ratelimit-reset": reset}, None)
                with self.assertRaises(detector.DetectorError) as caught:
                    detector.http_fetch(PATH)
                self.assertIn(str(code), str(caught.exception))
                self.assertRegex(str(caught.exception), r"1796990400|2026-12-11")
        sleep.assert_not_called()


class RunTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.state, self.out = root / "state", root / "out"
        self.bundle = fixture()
        self.job_reads = []
        self.queries = []
        clock = patch("detector.now", return_value=NOW)
        clock.start()
        self.addCleanup(clock.stop)

    def fetch(self, path):
        url = urlsplit(path)
        query = parse_qs(url.query)
        if url.path.endswith("/workflows/multi_arch_ci.yml/runs"):
            self.assertEqual(query["status"], ["completed"])
            self.queries.append(query)
            return {"total_count": 1, "workflow_runs": [self.bundle["run"]]}
        self.assertEqual(url.path, PATH)
        self.assertEqual(query["filter"], ["all"])
        self.assertEqual(query["per_page"], ["100"])
        self.job_reads.append(path)
        return {"total_count": len(self.bundle["jobs"]), "jobs": self.bundle["jobs"]}

    @patch("detector.flag_rule", stand_in)
    def test_new_flags_recovery_retries_and_alerts(self):
        self.bundle["jobs"].insert(0, dict(self.bundle["jobs"][0], id=799))
        detector.run(self.state, self.out, self.fetch)
        alert = self.out / "alert.md"
        self.assertIn("wsh8", alert.read_text())
        self.assertIn("https://github.com/ROCm/TheRock/actions/runs/80/job/800", alert.read_text())
        self.assertRegex(alert.read_text(), r"\b8\b")
        detector.run(self.state, self.out, self.fetch)
        self.assertFalse(alert.exists())
        self.assertEqual(len(self.job_reads), 1)
        self.assertIn("2026-12-10", self.queries[0]["created"][0])

        recovered = deepcopy(self.bundle["jobs"][0])
        recovered.update(id=802, run_attempt=3, completed_at="2026-12-11T01:00:00Z")
        recovered["steps"][0]["completed_at"] = recovered["steps"][0]["started_at"]
        self.bundle["run"]["run_attempt"] = 3
        self.bundle["jobs"].append(recovered)
        detector.run(self.state, self.out, self.fetch)
        self.assertFalse(alert.exists())
        status = (self.out / "status.md").read_text().lower()
        self.assertRegex(status, r"(?s)recover.*wsh8")
        saved = (self.state / "history.jsonl").read_text().splitlines()
        self.assertCountEqual([json.loads(row)["job_id"] for row in saved], [799, 800, 802])
        self.assertEqual(len(self.job_reads), 2)

    def test_checkpoint_overlap_and_expiry(self):
        checkpoint = {"last_success": "2026-12-10T12:00:00Z",
                      "seen": {"1:1": "2026-12-06T00:00:00Z"}}
        rows = detector.fetch_new(self.fetch, checkpoint)
        self.assertEqual(len(rows), 1)
        self.assertEqual(set(checkpoint["seen"]), {"80:2"})
        self.assertIn("2026-12-09", self.queries[0]["created"][0])

    @patch("detector.time.sleep")
    @patch("detector.urlopen")
    def test_persistent_job_page_502_restarts_with_25(self, opener, sleep):
        page_sizes = []

        def response(request, **kwargs):
            url = urlsplit(request.full_url)
            query = parse_qs(url.query)
            if url.path == PATH:
                size = int(query["per_page"][0])
                page_sizes.append(size)
                if size == 100:
                    raise HTTPError(PATH, 502, "Bad gateway", {}, None)
                payload = {"total_count": 1, "jobs": self.bundle["jobs"]}
            else:
                payload = {"total_count": 1, "workflow_runs": [self.bundle["run"]]}
            return io.BytesIO(json.dumps(payload).encode())

        opener.side_effect = response
        rows = detector.fetch_new(detector.http_fetch, {})
        self.assertEqual([r["job_id"] for r in rows], [800])
        self.assertEqual(page_sizes, [100, 100, 100, 100, 25])
        self.assertEqual(sleep.call_args_list, [call(1), call(2), call(4)])

    @patch("detector.flag_rule", stand_in)
    def test_history_retention(self):
        self.state.mkdir()
        expired = record(1, "old-host", "2026-10-31T20:00:00Z", 8)
        history = self.state / "history.jsonl"
        history.write_text(json.dumps(expired) + "\n")
        detector.run(self.state, self.out, self.fetch)
        self.assertEqual([json.loads(row)["job_id"] for row in history.read_text().splitlines()],
                         [800])

    @patch("detector.flag_rule", stand_in)
    def test_failed_run_keeps_state(self):
        detector.run(self.state, self.out, self.fetch)
        snapshot = {p.name: p.read_bytes() for p in self.state.glob("*")}
        self.assertEqual(set(snapshot), {"status.json", "history.jsonl", "checkpoint.json"})
        self.bundle["run"]["run_attempt"] += 1
        self.bundle["jobs"][0]["steps"][0]["name"] += " v2"
        with self.assertRaisesRegex(detector.DetectorError, "renamed"):
            detector.run(self.state, self.out, self.fetch)
        self.assertEqual(snapshot, {p.name: p.read_bytes() for p in self.state.glob("*")})

    def test_failed_state_replace_restores_previous_files(self):
        initial = {"history.jsonl": "old records", "checkpoint.json": "old checkpoint"}
        detector.save_files(self.state, initial)
        original_replace = Path.replace

        def replace(path, target):
            if path.name == "checkpoint.json":
                raise OSError("write failed")
            return original_replace(path, target)

        with patch.object(Path, "replace", replace), self.assertRaisesRegex(OSError, "write failed"):
            detector.save_files(self.state, {name: "new content" for name in initial})
        self.assertEqual({p.name: p.read_text() for p in self.state.iterdir()}, initial)

    def test_stale_data_saves_nothing(self):
        self.bundle["jobs"][0]["completed_at"] = "2026-12-09T11:59:59Z"
        with self.assertRaisesRegex(detector.DetectorError, "no windows-gfx1151 sanity-step data in 48 h"):
            detector.run(self.state, self.out, self.fetch)
        self.assertFalse(list(self.state.glob("*")))


class ReplayTests(unittest.TestCase):
    def test_copied_job_cannot_flag_healthy_machine_in_replay(self):
        base = dict(record(50, "CS-RORDMZ-DT244", "2026-12-09T10:05:00Z", 2),
                    started_at="2026-12-09T10:00:00Z")
        with tempfile.TemporaryDirectory() as tmp:
            result = detector.replay([base, base, dict(base, attempt=3, job_id=51)], Path(tmp))
            window = result["windows"][detector.WINDOWS[0]]
            self.assertEqual(window["coverage"]["jobs"], 1)
            self.assertEqual(window["false_alarms"], [])
            self.assertEqual(result["deduplication"], {"repeated_ids": 1, "rerun_copies": 1})
            self.assertIn("1 rerun", (Path(tmp) / "replay.md").read_text())

    def test_archive_audit_counts_duplicate_rows_before_label_filtering(self):
        suspect = fixture()
        other_job = dict(suspect["jobs"][0], id=801, labels=["linux"])
        suspect["jobs"].extend([other_job, other_job])
        clean = fixture()
        clean["run"]["id"] = 90
        clean["jobs"][0]["id"] = 900

        with tempfile.TemporaryDirectory() as tmp:
            data, out = Path(tmp) / "data", Path(tmp) / "out"
            data.mkdir()
            for bundle in (suspect, clean):
                (data / f"{bundle['run']['id']}.json").write_text(json.dumps(bundle))
            for exclude, expected in [(False, 2), (True, 1)]:
                args = ["replay", "--data", str(data), "--out", str(out)]
                if exclude:
                    args.append("--exclude-overlaps")
                self.assertEqual(detector.main(args), 0)
                report = json.loads((out / "replay.json").read_text())
                self.assertEqual(report["archive"], {
                    "run_files": 2, "runs_with_repeated_job_ids": [80],
                    "repeated_rows": 1, "exclude_overlaps": exclude})
                self.assertEqual(report["windows"][detector.WINDOWS[1]]["coverage"]["jobs"], expected)
                self.assertIn("2 run files, 1 with repeated job IDs", (out / "replay.md").read_text())

    def test_advance_warning_uses_only_checks_finished_before_job_start(self):
        def at(hour):
            return f"2026-12-10T{hour:02d}:00:00Z"

        rows = [
            dict(record(1, "wsh8", at(3), 8), started_at=at(1)),
            dict(record(2, "wsh8", at(4), 8), started_at=at(2)),
            # Already running when the second slow check finishes.
            dict(record(3, "wsh8", at(5), 8, "failure"), started_at=at(3)),
            # GitHub's second-resolution timestamps cannot order a tie.
            dict(record(4, "wsh8", at(6), 8), started_at=at(4)),
            dict(record(5, "wsh8", at(7), 8, "failure"), started_at=at(5)),
            record(6, "wsh8", at(8), 8),  # Archived record without a start.
            dict(record(7, "other", at(9), 0), started_at=at(10)),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            result = detector.replay([*reversed(rows), rows[0]], tmp)
            markdown = (Path(tmp) / "replay.md").read_text()
        window = result["windows"][detector.WINDOWS[1]]
        self.assertEqual(window["outcomes_at_start"], {
            "flagged": {"jobs": 1, "failures": 1, "percent": 100},
            "not_flagged": {"jobs": 4, "failures": 1, "percent": 25},
            "unknown": {"jobs": 2, "failures": 0, "percent": 0},
        })
        self.assertEqual(window["outcomes"]["flagged"]["jobs"], 4)
        self.assertIn("before job start", markdown)

    def test_later_jobs_get_their_own_window_and_keep_prior_evidence(self):
        rows = [
            record(1, "wsh8", "2026-12-09T22:00:00Z", 8),
            record(2, "wsh8", "2026-12-09T23:00:00Z", 8),
            dict(record(3, "wsh8", "2026-12-11T01:00:00Z", 0),
                 started_at="2026-12-10T23:59:00Z"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            windows = detector.replay(rows, tmp)["windows"]
        before, day, later = windows.values()
        self.assertEqual(day["coverage"]["jobs"], 0)
        self.assertEqual(before["coverage"]["machines"], 1)
        self.assertEqual(before["coverage"]["known_slow_seen"], 1)
        self.assertEqual(before["coverage"]["known_healthy_seen"], 0)
        self.assertEqual(later["coverage"]["jobs"], 1)
        self.assertEqual(later["outcomes_at_start"]["flagged"]["jobs"], 1)

    def test_recovery_while_a_job_is_running_preserves_its_start_state(self):
        def at(hour):
            return f"2026-12-10T{hour:02d}:00:00Z"

        # Flag at 02:00, recover at 05:00 after the third fast check.
        rows = [record(i, "wsh8", at(i), seconds)
                for i, seconds in enumerate([8, 8, 0, 0, 0], start=1)]
        rows.extend(dict(record(i, "wsh8", at(i), 0), started_at=at(start))
                    for i, start in [(7, 4), (8, 5), (9, 6)])
        with tempfile.TemporaryDirectory() as tmp:
            report = detector.replay(rows, tmp)
        counts = report["windows"][detector.WINDOWS[1]]["outcomes_at_start"]
        self.assertEqual({k: v["jobs"] for k, v in counts.items()},
                         {"flagged": 2, "not_flagged": 1, "unknown": 5})

    @patch("detector.flag_rule", stand_in)
    def test_simultaneous_jobs_use_only_earlier_completions(self):
        at = "2026-12-10T04:00:00Z"
        rows = [record(1, "wsh8", at, 8), record(2, "wsh8", at, 8, "failure")]
        with tempfile.TemporaryDirectory() as tmp:
            report = detector.replay(rows, tmp)
            markdown = (Path(tmp) / "replay.md").read_text()
        self.assertIn("No data in this window. This is not a test.", markdown)
        outcomes = report["windows"]["12/10 (rule picked from this day)"]["outcomes"]
        self.assertEqual(outcomes["flagged"]["jobs"], 0)
        self.assertEqual(outcomes["not_flagged"]["jobs"], 2)

    @patch("detector.flag_rule", stand_in)
    def test_timeline_and_outcomes(self):
        old = "before 12/10 (real test)"
        day = "12/10 (rule picked from this day)"
        healthy = "CS-RORDMZ-DT218"
        rows = [
            record(1, "wsh8", "2026-12-09T22:00:00Z", 8),
            record(2, "wsh8", "2026-12-09T23:00:00Z", 8, "failure"),
            record(3, "wshsh3", "2026-12-09T23:30:00Z", 0),
            record(4, "wsh8", "2026-12-10T00:00:00Z", 0, "failure"),
            record(5, healthy, "2026-12-10T01:00:00Z", 8),
            record(6, "unlisted-host", "2026-12-10T02:00:00Z", 8, "failure"),
            record(7, healthy, "2026-12-10T03:00:00Z", 0),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            report = detector.replay(list(reversed(rows)), out)
            self.assertEqual(report, json.loads((out / "replay.json").read_text()))
            markdown = (out / "replay.md").read_text()
        for heading in [old, day, "needs a human look"]:
            self.assertIn(heading, markdown)
        before, after = report["windows"][old], report["windows"][day]
        self.assertEqual(before["catches"], ["wsh8"])
        self.assertEqual(before["misses"], ["wshsh3"])
        self.assertEqual(after["false_alarms"], [healthy])
        self.assertEqual(after["unlisted"], ["unlisted-host"])
        events = {event["machine"]: event for event in report["events"]}
        self.assertEqual(events["wsh8"]["flagged_at"], rows[0]["completed_at"])
        self.assertEqual(events["wsh8"]["unflagged_at"], rows[3]["completed_at"])
        self.assertIsNone(events["unlisted-host"]["unflagged_at"])
        lead = report["lead_times"]["wsh8"]
        self.assertEqual(lead["first_flag"], rows[0]["completed_at"])
        self.assertAlmostEqual(lead["hours_before"], 13 + 35 / 60 + 3 / 3600, delta=0.05)
        for window, key, jobs, failures, percent in [
            (before, "flagged", 1, 1, 100), (before, "not_flagged", 2, 0, 0),
            (after, "flagged", 2, 1, 50), (after, "not_flagged", 2, 1, 50),
        ]:
            group = window["outcomes"][key]
            self.assertEqual((group["jobs"], group["failures"], group["percent"]),
                             (jobs, failures, percent))
