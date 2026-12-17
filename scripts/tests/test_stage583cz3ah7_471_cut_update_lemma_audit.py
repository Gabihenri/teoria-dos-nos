import json
import unittest
from pathlib import Path


class TestCutUpdateLemmaAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        result_path = Path("result.json")
        if result_path.exists():
            cls.result = json.loads(result_path.read_text(encoding="utf-8"))
        else:
            import sys
            sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
            from scripts.verify_stage583cz3ah7_471_cut_update_lemma_audit import verify
            cls.result = verify()

    def test_both_secondary_events_satisfy_exchange_cut_conditions(self):
        self.assertEqual(self.result["event_count"], 2)
        self.assertTrue(self.result["all_exchange_cut_conditions_verified"])

    def test_cut_update_formula_predicts_both_slope_drops(self):
        self.assertEqual([e["observed_slope_drop"] for e in self.result["events"]], [1, 3])
        for event in self.result["events"]:
            self.assertEqual(event["observed_slope_drop"], event["other_chord_boundary_drop"])


if __name__ == "__main__":
    unittest.main()
