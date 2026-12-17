import unittest

from scripts.verify_stage583cz3ah7_431_fundamental_cycle_signatures import (
    fundamental_cycle_signature,
)

TREE = {(0, 2), (1, 3), (2, 3), (2, 4), (2, 7), (4, 5), (6, 7)}


class TestFundamentalCycleSignatures(unittest.TestCase):
    def test_tree_edge_has_no_chord_cycle(self):
        self.assertIsNone(fundamental_cycle_signature((0, 2), TREE))

    def test_chord_cycle_contains_chord_and_tree_path(self):
        cycle = fundamental_cycle_signature((0, 1), TREE)
        self.assertEqual(cycle, {(0, 1), (0, 2), (2, 3), (1, 3)})

    def test_cycle_is_undirected(self):
        self.assertEqual(
            fundamental_cycle_signature((1, 0), TREE),
            fundamental_cycle_signature((0, 1), TREE),
        )


if __name__ == "__main__":
    unittest.main()
