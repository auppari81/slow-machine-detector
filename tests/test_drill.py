import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

from scripts import drill


class DrillTests(unittest.TestCase):
    def test_drill_runs_offline_and_reports_incident_evidence(self):
        with patch("detector.urlopen", side_effect=AssertionError("drill made a network request")), \
                redirect_stdout(io.StringIO()) as output:
            self.assertEqual(drill.main(), 0)
        self.assertEqual(output.getvalue().count("PASS  "), 5)
        self.assertIn("43406912257/job/131981366775", output.getvalue())

    def test_broken_detector_fails_the_drill(self):
        with patch("detector.flag_rule", return_value=False), redirect_stdout(io.StringIO()), \
                redirect_stderr(io.StringIO()) as error:
            self.assertEqual(drill.main(), 1)
        self.assertIn("Slow checks did not open an alert", error.getvalue())
