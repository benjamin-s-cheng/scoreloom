import os
import tempfile
import unittest

from scoreloom.loop import evaluate_and_store
from scoreloom.rubric import rubric_table, weighted
from scoreloom.runs import RunLog
from scoreloom.suite import judge_extra
from scoreloom.trend import latest_failure_ids, trend


class RubricTests(unittest.TestCase):
    def test_missing_phrase_is_called_out(self):
        row = judge_extra(
            {"id": "shift-key", "gold": "pinky", "must_include": ["pinky"], "min_recall": 0.3},
            "I don't have that in the bench notes.",
        )
        self.assertIn("pinky", rubric_table([row])[0]["note"])
        self.assertLess(weighted(row), 0.5)

    def test_trend_sees_two_runs(self):
        log = RunLog(os.path.join(tempfile.mkdtemp(), "runs.sqlite"))
        first = evaluate_and_store(log)
        second = evaluate_and_store(log)
        series = trend(log)
        self.assertEqual(len(series["points"]), 2)
        self.assertEqual(series["failed_deltas"], [0])
        self.assertEqual(latest_failure_ids(first), latest_failure_ids(second))
        self.assertIn("shift-key", latest_failure_ids(first))
        log.close()


if __name__ == "__main__":
    unittest.main()
