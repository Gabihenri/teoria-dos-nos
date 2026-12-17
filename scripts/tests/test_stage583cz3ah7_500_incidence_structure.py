import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_500_incidence_structure import (
    theoretical_signatures, verify
)


class TestAH500IncidenceStructure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_eight_structural_patterns(self):
        patterns = theoretical_signatures()
        self.assertEqual(len(patterns), 8)
        self.assertTrue(all(u == 6-a-b-c for a,b,c,u in patterns))

    def test_real_census_matches_all_patterns(self):
        self.assertTrue(self.result["all_theoretical_patterns_observed"])
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)
        self.assertEqual(self.result["incidence_classes"], 8)

    def test_reversal_pairs_and_histogram_transpose(self):
        self.assertEqual(self.result["self_reverse_classes"], 4)
        self.assertEqual(self.result["paired_classes"], 4)
        self.assertEqual(self.result["class_reversal_transpose_checks"], 8)


if __name__ == "__main__":
    unittest.main()
