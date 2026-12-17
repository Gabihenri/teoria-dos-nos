import unittest

from scripts.verify_stage583cz3ah7_429_interaction_residuals import (
    interaction_residual,
    summarize,
)


class TestInteractionResiduals(unittest.TestCase):
    def test_zero_residual_for_additive_profile(self):
        self.assertEqual(interaction_residual(17, 16, 14, 13), 0)

    def test_negative_interaction(self):
        self.assertEqual(interaction_residual(20, 16, 15, 10), -1)

    def test_positive_interaction(self):
        self.assertEqual(interaction_residual(10, 14, 15, 20), 1)

    def test_summary_counts_signs(self):
        result = summarize([-2, 0, 0, 3])
        self.assertEqual(result["zero_count"], 2)
        self.assertEqual(result["positive_count"], 1)
        self.assertEqual(result["negative_count"], 1)
        self.assertEqual(result["minimum"], -2)
        self.assertEqual(result["maximum"], 3)


if __name__ == "__main__":
    unittest.main()
