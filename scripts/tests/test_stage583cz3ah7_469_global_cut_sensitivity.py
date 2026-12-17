import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from scripts.verify_stage583cz3ah7_469_global_cut_sensitivity import verify


class TestGlobalCutSensitivityFormula(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_all_spanning_tree_edge_pairs_are_checked(self):
        self.assertEqual(self.result["vertices"], 8)
        self.assertEqual(self.result["edges"], 18)
        self.assertEqual(
            self.result["coefficient_checks"],
            self.result["spanning_tree_count"] * self.result["edges"],
        )

    def test_tree_edges_and_chords_are_both_covered(self):
        self.assertGreater(self.result["tree_edge_cases"], 0)
        self.assertGreater(self.result["chord_cases"], 0)
        self.assertEqual(
            self.result["tree_edge_cases"] + self.result["chord_cases"],
            self.result["coefficient_checks"],
        )

    def test_every_sensitivity_coefficient_matches_the_cut_formula(self):
        self.assertTrue(self.result["all_coefficients_match_cut_formula"])
        self.assertGreaterEqual(self.result["maximum_coefficient"], 1)


if __name__ == "__main__":
    unittest.main()
