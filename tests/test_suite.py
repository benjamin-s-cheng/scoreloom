import json
import os
import unittest

from scoreloom.bot import answer
from scoreloom.config import ROOT, cases_path
from scoreloom.loop import evaluate
from scoreloom.metrics import judge_case
from scoreloom.runs import load_cases
from scoreloom.suite import compare_runs, counts, gate, is_refusal, judge_extra, slice_rows, variant_answer


class SuiteTests(unittest.TestCase):
    def test_counts_and_refusal(self):
        scored = counts("basil potted march", "basil potted march")
        self.assertEqual(scored["precision"], 1.0)
        self.assertEqual(scored["recall"], 1.0)
        self.assertTrue(is_refusal("I don't have that in the bench notes."))
        self.assertFalse(is_refusal("The basil was potted on 2 March 2026."))

    def test_current_bot_still_fails_shift_and_gate_allows_one(self):
        summary = evaluate()
        self.assertEqual(summary["failed"], 1)
        decision = gate(summary, max_failed=1)
        self.assertTrue(decision["ok"])
        self.assertFalse(gate(summary, max_failed=0)["ok"])

    def test_taught_variant_fixes_shift_without_regressing(self):
        cases = load_cases(cases_path())
        before = evaluate(cases)
        path = os.path.join(ROOT, "data", "variants", "taught.json")
        with open(path, "r", encoding="utf-8") as handle:
            snippets = json.load(handle)

        def predict(question):
            return variant_answer(question, snippets)

        after_rows = []
        for case in cases:
            row = judge_case(case, predict(case["question"]))
            row["tag"] = "notes"
            after_rows.append(row)
        after = {"passed": sum(1 for row in after_rows if row["passed"]), "failed": sum(1 for row in after_rows if not row["passed"]), "cases": after_rows}
        diff = compare_runs(before, after)
        self.assertIn("shift-key", diff["improved"])
        self.assertEqual(diff["regressed"], [])
        self.assertGreater(after["passed"], before["passed"])

    def test_slices_group_tags(self):
        case = {"id": "refund", "tag": "policy", "gold": "no refund", "must_include": [], "min_recall": 0, "expect_refusal": True}
        row = judge_extra(case, "I don't have a refund button.")
        self.assertTrue(row["passed"])
        self.assertEqual(slice_rows([row])[0]["tag"], "policy")


if __name__ == "__main__":
    unittest.main()
