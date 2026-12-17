import unittest

from scripts.verify_stage583cz3ah7_435_nonzero_pair_decomposition import (
    canonical_pair_and_deltas,
    decompose_nonzero_pairs,
)


class TestNonzeroPairDecomposition(unittest.TestCase):
    def test_canonicalization_keeps_delta_attached_to_edge(self):
        pair, deltas = canonical_pair_and_deltas(
            [[2, 3], [0, 1]], [1, -1]
        )
        self.assertEqual(pair, ((0, 1), (2, 3)))
        self.assertEqual(deltas, (-1, 1))

    def test_decomposition_preserves_zero_scenarios_within_selected_pairs(self):
        records = [
            {"edges": [[0, 1], [0, 2]], "deltas": [-1, -1],
             "mst_cost_interaction": 0, "secondary_interaction": 0},
            {"edges": [[0, 1], [0, 2]], "deltas": [-1, 1],
             "mst_cost_interaction": 0, "secondary_interaction": -2},
            {"edges": [[0, 1], [0, 2]], "deltas": [1, -1],
             "mst_cost_interaction": 0, "secondary_interaction": 0},
            {"edges": [[0, 1], [0, 2]], "deltas": [1, 1],
             "mst_cost_interaction": 1, "secondary_interaction": 0},
        ]
        result = decompose_nonzero_pairs(records)
        self.assertEqual(result["distinct_pairs_with_nonzero_residuals"], 1)
        self.assertEqual(result["nonzero_scenarios"], 2)
        profile = result["profiles"][0]
        self.assertEqual(profile["valid_scenarios"], 4)
        self.assertEqual(profile["nonzero_scenarios"], 2)
        self.assertEqual(profile["nonzero_by_direction"], {"-+": 1, "++": 1})
        self.assertEqual(profile["cost_nonzero_count"], 1)
        self.assertEqual(profile["secondary_nonzero_count"], 1)


if __name__ == "__main__":
    unittest.main()
