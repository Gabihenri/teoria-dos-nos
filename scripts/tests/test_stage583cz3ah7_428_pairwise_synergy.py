import unittest

from scripts.verify_stage583cz3ah7_428_pairwise_synergy import (
    classify_pair_outcome,
    _signature,
)


def row(cost, mst_count, secondary, minimizers, trees):
    return {
        "mst_cost": cost,
        "mst_count": mst_count,
        "secondary_minimum": secondary,
        "secondary_minimizer_count": minimizers,
        "selected_trees": trees,
    }


class TestPairwiseSynergyClassification(unittest.TestCase):
    def setUp(self):
        self.base = row(15, 2, 124, 1, [[[0, 2], [1, 3]]])
        self.a = row(14, 1, 120, 1, [[[0, 2], [2, 3]]])
        self.b = row(16, 2, 125, 1, [[[1, 3], [2, 4]]])

    def test_same_as_both_isolated(self):
        self.assertEqual(
            classify_pair_outcome(_signature(self.a), self.a, self.a, self.base),
            "same_as_both_isolated",
        )

    def test_matches_one_isolated(self):
        self.assertEqual(
            classify_pair_outcome(_signature(self.a), self.a, self.b, self.base),
            "matches_edge_a_only",
        )

    def test_cancellation_to_baseline(self):
        self.assertEqual(
            classify_pair_outcome(_signature(self.base), self.a, self.b, self.base),
            "cancellation_to_baseline",
        )

    def test_novel_combined_outcome(self):
        combined = row(13, 1, 117, 1, [[[0, 2], [4, 5]]])
        self.assertEqual(
            classify_pair_outcome(_signature(combined), self.a, self.b, self.base),
            "novel_combined_outcome",
        )


if __name__ == "__main__":
    unittest.main()
