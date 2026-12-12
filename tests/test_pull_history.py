import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

from scripts import pull_history


class HistoryPullTests(unittest.TestCase):
    def test_partial_pages_are_retried_and_only_complete_runs_are_cached(self):
        jobs = [{"id": i, "steps": [{"name": "Test"}]} for i in (1, 2)]
        requests = []
        healthy = False

        def api(path):
            query = parse_qs(urlsplit(path).query)
            size, page = int(query["per_page"][0]), int(query["page"][0])
            requests.append((size, page))
            if healthy and size == 25:
                return {"jobs": jobs, "total_count": 2}
            return {"jobs": jobs[:1] if page == 1 else [], "total_count": 2}

        with tempfile.TemporaryDirectory() as tmp, patch.object(pull_history, "OUT", Path(tmp)), \
                patch.object(pull_history, "api", api), redirect_stdout(io.StringIO()) as log:
            self.assertEqual(pull_history.save_run({"id": 80}), 1)
            self.assertIn("incomplete", log.getvalue())
            self.assertEqual(list(Path(tmp).iterdir()), [])
            self.assertEqual(requests, [(100, 1), (100, 2), (25, 1), (25, 2)])

            healthy = True
            requests.clear()
            self.assertEqual(pull_history.save_run({"id": 80}), 0)
            saved = json.loads((Path(tmp) / "80.json").read_text())
            self.assertEqual([job["id"] for job in saved["jobs"]], [1, 2])
            self.assertEqual(requests, [(100, 1), (100, 2), (25, 1)])
