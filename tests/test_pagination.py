import hashlib
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import Mock, patch
from urllib.parse import parse_qs, urlsplit

import detector
from scripts import github_pages, pull_history


def response(ids, total, key="jobs"):
    return {key: [{"id": i} for i in ids], "total_count": total}


class PaginationTests(unittest.TestCase):
    def test_rejects_duplicate_missing_and_shifting_ids_or_count(self):
        for key in ("jobs", "workflow_runs"):
            for first, last, reason in [
                (response([7], 2, key), response([7], 2, key), "duplicate id"),
                (response([7], 2, key), response([None], 2, key), "invalid id"),
                (response([7], 2, key), response([8], 1, key), "total_count changed"),
                (response([7], 2, key), response([8, 9], 2, key), "inconsistent list"),
                (response([7], 2, key), response([], 2, key), "incomplete"),
            ]:
                with self.subTest(key=key, reason=reason):
                    fetch = Mock(side_effect=[first, last, first, last])
                    with self.assertRaisesRegex(github_pages.PageError, reason):
                        github_pages.pages(fetch, "/list", key)
                    self.assertEqual(fetch.call_count, 4)

    def test_restarts_mixed_jobs_by_attempt_and_discards_partial_pages(self):
        requests = []

        def fetch(path):
            url = urlsplit(path)
            page = parse_qs(url.query)["page"]
            requests.append((url.path, page))
            if url.path == "/runs/80/jobs":
                return response([9], 2)
            if url.path.endswith("/attempts/1/jobs"):
                return response([10], 1)
            if url.path.endswith("/attempts/2/jobs"):
                return response([11, 12], 2)
            self.fail(path)

        jobs = github_pages.run_jobs(fetch, "/runs/80", 2)
        self.assertEqual([(j["id"], j["run_attempt"]) for j in jobs], [(10, 1), (11, 2), (12, 2)])
        self.assertEqual(requests, [("/runs/80/jobs", ["1"]), ("/runs/80/jobs", ["2"]),
                                    ("/runs/80/attempts/1/jobs", ["1"]), ("/runs/80/attempts/2/jobs", ["1"])])

    def test_late_attempt_is_bounded_by_listed_snapshot(self):
        new_attempt = {"total_count": 1, "jobs": [{"id": 12, "run_attempt": 2}]}
        fetch = Mock(side_effect=[new_attempt, response([7], 1)])
        self.assertEqual(github_pages.run_jobs(fetch, "/runs/80", 1), [{"id": 7, "run_attempt": 1}])
        self.assertIn("/attempts/1/jobs?", fetch.call_args.args[0])

    def test_duplicate_across_attempts_does_not_advance_live_checkpoint(self):
        checkpoint = {"last_success": "2026-12-10T12:00:00Z", "seen": {"7:1": "2026-12-10T11:00:00Z"}}
        original = json.dumps(checkpoint, sort_keys=True)
        fixture = Path(__file__).parent / "fixtures/run.json"
        initial = json.loads(fixture.read_text())["run"]

        def fetch(path):
            if "/workflows/" in path:
                return {"total_count": 1, "workflow_runs": [initial]}
            if "/attempts/" in path:
                return response([10], 1)
            return response([10, 10], 2)

        with (patch("detector.now", return_value=detector.datetime.fromisoformat("2026-12-11T02:00:00Z")),
              self.assertRaisesRegex(detector.DetectorError, "duplicate id 10")):
            detector.fetch_new(fetch, checkpoint)
        self.assertEqual(json.dumps(checkpoint, sort_keys=True), original)

    def test_attempt_membership_mismatch_is_rejected(self):
        fetch = Mock(return_value={"total_count": 1, "jobs": [{"id": 7, "run_attempt": 2}]})
        with self.assertRaisesRegex(github_pages.PageError, "another attempt"):
            github_pages.attempt_jobs(fetch, "/runs/80", 1)


class CacheRepairTests(unittest.TestCase):
    def test_repairs_only_suspect_runs_and_preserves_snapshot_on_error_and_retry(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source"
            destination = Path(tmp) / "repaired"
            source.mkdir()
            good = source / "81.json"
            bad = source / "80.json"
            good.write_text(json.dumps({"run": {"id": 81}, "jobs": [{"id": 9}]}))
            original = json.dumps({"run": {"id": 80}, "jobs": [{"id": 10}, {"id": 10}]}).encode()
            bad.write_bytes(original)
            valid = False
            run = {"id": 80, "run_attempt": 2, "status": "completed"}

            def api(path):
                if path.endswith("/runs/80"):
                    return run
                number = 1 if "/attempts/1/jobs" in path else 2
                self.assertIn(f"/attempts/{number}/jobs", path)
                job_id = 11 if number == 2 and valid else 10
                return {"total_count": 1, "jobs": [{"id": job_id, "steps": [{"name": "Test"}]}]}

            with patch.object(pull_history, "OUT", source), patch.object(pull_history, "api", side_effect=api) as reads, \
                    patch.object(pull_history, "wait_for_quota"), redirect_stdout(io.StringIO()):
                self.assertEqual(pull_history.save_run(run), 1)
                with self.assertRaisesRegex(detector.DetectorError, "separate directory"):
                    pull_history.repair_cache(source)
                reads.assert_not_called()
                self.assertEqual(pull_history.repair_cache(destination), 1)
                self.assertEqual(list(destination.iterdir()), [])
                self.assertEqual(bad.read_bytes(), original)
                valid = True
                self.assertEqual(pull_history.repair_cache(destination), 0)
                repaired = destination / bad.name
                bundle = json.loads(repaired.read_text())
                self.assertEqual(bundle["repair"]["source_sha256"], hashlib.sha256(original).hexdigest())
                self.assertEqual(bundle["run"]["run_attempt"], 2)
                self.assertEqual([j["id"] for j in bundle["jobs"]], [10, 11])
                self.assertEqual(bad.read_bytes(), original)
                self.assertFalse((destination / good.name).exists())
                reads.reset_mock()
                self.assertEqual(pull_history.repair_cache(destination), 0)
                reads.assert_not_called()
