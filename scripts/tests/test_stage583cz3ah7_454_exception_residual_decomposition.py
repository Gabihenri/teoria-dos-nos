import unittest

from scripts.verify_stage583cz3ah7_454_exception_residual_decomposition import (
    decompose, scenario_key,
)


class TestExceptionResidualDecomposition(unittest.TestCase):
    def test_signed_second_difference_reconstruction(self):
        row = {
            "edges": [[0, 1], [1, 3]],
            "deltas": [-1, 1],
            "pair_secondary_minimum": 12,
            "isolated_a": {"secondary_minimum": 5},
            "isolated_b": {"secondary_minimum": 8},
        }
        result = decompose(row, 4, (0, 1), (1, 3))
        self.assertEqual(result["signed_sum"], [12, -5, -8, 4])
        self.assertEqual(result["reconstructed_secondary_interaction"], 3)

    def test_scenario_key_uses_edge_identity_not_storage_order(self):
        row = {"edges": [[1, 3], [0, 1]], "deltas": [1, -1]}
        self.assertEqual(scenario_key(row, (0, 1), (1, 3)), (-1, 1))

    def test_isolated_profiles_are_bound_to_edge_identity(self):
        row = {
            "edges": [[1, 3], [0, 1]],
            "deltas": [1, -1],
            "pair_secondary_minimum": 12,
            "isolated_a": {"secondary_minimum": 8},
            "isolated_b": {"secondary_minimum": 5},
        }
        result = decompose(row, 4, (0, 1), (1, 3))
        self.assertEqual(result["isolated_exchanged_edge_secondary_minimum"], 5)
        self.assertEqual(result["isolated_companion_edge_secondary_minimum"], 8)
        self.assertEqual(result["reconstructed_secondary_interaction"], 3)


if __name__ == "__main__":
    unittest.main()
