import unittest

from scoreloom.bot import answer
from scoreloom.config import cases_path
from scoreloom.loop import evaluate
from scoreloom.resample import blame, by_tag, resample
from scoreloom.runs import load_cases


class ResampleTests(unittest.TestCase):
    def test_all_pass_interval_is_zero(self):
        band = resample([{"passed": True}, {"passed": True}], draws=20, seed=2)
        self.assertEqual(band["mean_failed"], 0.0)
        self.assertEqual(band["high"], 0.0)

    def test_current_bot_failure_band_includes_the_known_miss(self):
        summary = evaluate()
        band = resample(summary["cases"], draws=30, seed=3)
        self.assertGreater(band["mean_failed"], 0)
        self.assertLessEqual(band["low"], band["mean_failed"])
        self.assertGreaterEqual(band["high"], band["mean_failed"])
        tagged = []
        for row in summary["cases"]:
            tagged.append({"id": row["id"], "passed": row["passed"], "tag": "notes"})
        self.assertEqual(by_tag(tagged)[0]["failed"], 1)
        self.assertEqual(blame(load_cases(cases_path()), answer), ["shift-key"])


if __name__ == "__main__":
    unittest.main()
