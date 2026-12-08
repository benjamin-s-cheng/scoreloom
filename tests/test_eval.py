import os
import tempfile
import unittest

from scoreloom.loop import evaluate, evaluate_and_store
from scoreloom.metrics import token_f1
from scoreloom.runs import RunLog


class MetricTests(unittest.TestCase):
    def test_identical_answers_score_one(self):
        self.assertAlmostEqual(token_f1("basil potted march", "basil potted march"), 1.0)

    def test_shift_case_fails_and_the_others_pass(self):
        summary = evaluate()
        by_id = {row["id"]: row for row in summary["cases"]}
        self.assertTrue(by_id["basil-date"]["passed"])
        self.assertTrue(by_id["springs"]["passed"])
        self.assertFalse(by_id["shift-key"]["passed"])
        self.assertIn("pinky", by_id["shift-key"]["missing"])
        self.assertEqual(summary["passed"], 2)
        self.assertEqual(summary["failed"], 1)


class LogTests(unittest.TestCase):
    def test_latest_round_trip(self):
        folder = tempfile.mkdtemp()
        log = RunLog(os.path.join(folder, "runs.sqlite"))
        summary = evaluate_and_store(log)
        self.assertEqual(log.latest()["failed"], summary["failed"])
        log.close()


if __name__ == "__main__":
    unittest.main()
