import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.verify_stage583cz3ah7_490_laurent_projection_information_loss import verify


class TestAH490LaurentProjectionInformationLoss(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_full_census_and_support(self):
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)
        self.assertEqual(self.result["incidence_class_count"], 8)
        self.assertEqual(self.result["joint_pair_support_summed_over_classes"], 348)

    def test_projection_is_lossy(self):
        self.assertGreater(self.result["support_collision_excess"], 0)
        self.assertGreater(self.result["difference_fibers_with_multiple_joint_pairs"], 0)
        self.assertGreaterEqual(
            self.result["maximum_distinct_pairs_in_one_difference_fiber"], 2
        )

    def test_projection_semantics(self):
        self.assertIn("preserves the weighted distribution of X-Y",
                      self.result["conclusion"])


if __name__ == "__main__":
    unittest.main()
