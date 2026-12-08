import unittest

from scoreloom.difftext import cases_digest, same_cases, token_diff
from scoreloom.latency import judge_latency, summarize_timings


class DiffTests(unittest.TestCase):
    def test_missing_pinky(self):
        diff = token_diff("I don't have that in the bench notes.", "Shift went back on the pinky.")
        self.assertIn("pinky", diff["missing"])
        self.assertTrue(diff["extra"])

    def test_digest_ignores_key_order(self):
        left = [{"id": "a", "question": "q"}]
        right = [{"question": "q", "id": "a"}]
        self.assertTrue(same_cases(left, right))
        self.assertNotEqual(cases_digest(left), cases_digest(left + [{"id": "b"}]))


class LatencyTests(unittest.TestCase):
    def test_one_slow_call_fails_the_budget(self):
        self.assertTrue(judge_latency(12, 50)["ok"])
        summary = summarize_timings([10, 12, 80], 50)
        self.assertEqual(summary["over"], 1)
        self.assertFalse(summary["ok"])
        self.assertEqual(summary["max_ms"], 80)


if __name__ == "__main__":
    unittest.main()
