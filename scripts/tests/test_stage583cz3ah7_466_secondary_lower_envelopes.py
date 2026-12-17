import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from fractions import Fraction

from scripts.verify_stage583cz3ah7_466_secondary_lower_envelopes import verify


class TestSecondaryLowerEnvelopes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_all_edges_have_two_primary_sides(self):
        self.assertEqual(self.result["vertices"], 8)
        self.assertEqual(self.result["edge_count"], 18)
        self.assertEqual(len(self.result["edge_results"]), 18)
        for row in self.result["edge_results"]:
            Fraction(row["primary_switch_delta"])
            self.assertEqual(row["left_secondary_envelope_domain"]["upper"],
                             row["primary_switch_delta"])

    def test_secondary_switches_are_exact_and_inside_primary_cells(self):
        for row in self.result["edge_results"]:
            critical = Fraction(row["primary_switch_delta"])
            lower = -Fraction(row["baseline_weight"])
            for side in ("left", "right"):
                for event in row[f"{side}_secondary_switches"]:
                    delta = Fraction(event["delta"])
                    self.assertGreater(delta, lower)
                    if side == "left":
                        self.assertLess(delta, critical)
                    else:
                        self.assertGreater(delta, critical)
                    self.assertGreaterEqual(event["at_minimizer_count"], 2)

    def test_cells_cover_each_side_without_crossing_primary_switch(self):
        for row in self.result["edge_results"]:
            critical = Fraction(row["primary_switch_delta"])
            for cell in row["left_secondary_open_cells"]:
                self.assertLessEqual(Fraction(cell["interval"]["upper"]), critical)
            for cell in row["right_secondary_open_cells"]:
                self.assertGreaterEqual(Fraction(cell["interval"]["lower"]), critical)


    # Equality is allowed at an open interval boundary; the endpoint itself is excluded.\n# This test file is run directly by its workflow.\n\n\nif __name__ == "__main__":
    unittest.main()
