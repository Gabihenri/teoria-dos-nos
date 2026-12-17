import unittest

from scripts.verify_stage583cz3ah7_445_alternative_mst_geometry import (
    VERTICES, alternative_primary_tree, cross_tabulate, pair_geometry, tree_adjacency, tree_path,
)


class TestAlternativeMstGeometry(unittest.TestCase):
    def test_alternative_primary_minimizer_is_spanning_tree(self):
        tree = alternative_primary_tree()
        adjacency = tree_adjacency(tree)
        self.assertEqual(len(tree), 7)
        reached = {v for v in VERTICES if tree_path(adjacency, 0, v)}
        self.assertEqual(reached, set(VERTICES))

    def test_exchange_changes_exactly_two_edges(self):
        from scripts.verify_stage583cz3ah7_421_lexicographic_mst_selection import verify
        selected = {tuple(e) for e in verify()["selected_tree_edges"]}
        alternative = alternative_primary_tree()
        self.assertEqual(len(selected ^ alternative), 2)

    def test_pair_geometry_uses_supplied_tree(self):
        tree = alternative_primary_tree()
        tree_edge = next(iter(tree))
        chord = next(e for e in [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7),
                                 (1, 2), (1, 4), (1, 5), (1, 6), (1, 7), (2, 5), (2, 6),
                                 (3, 4), (3, 5), (3, 6), (3, 7), (4, 6), (4, 7), (5, 6), (5, 7)]
                      if e not in tree)
        self.assertEqual(pair_geometry((tree_edge, chord), tree)["type"], "chord_tree")

    def test_four_state_partition_and_conservation(self):
        records = [
            {"edges": [[0, 1], [2, 3]], "mst_cost_interaction": 1, "secondary_interaction": 1},
            {"edges": [[0, 1], [2, 3]], "mst_cost_interaction": 0, "secondary_interaction": 1},
            {"edges": [[0, 2], [2, 4]], "mst_cost_interaction": 1, "secondary_interaction": 0},
            {"edges": [[0, 2], [2, 4]], "mst_cost_interaction": 0, "secondary_interaction": 0},
        ]
        classes = cross_tabulate(records, lambda pair: {"type": "tree_tree" if pair[0] == (0, 1) else "chord_tree"})
        self.assertEqual(classes["tree_tree"]["state_counts"]["both"], 1)
        self.assertEqual(classes["tree_tree"]["state_counts"]["secondary_only"], 1)
        self.assertEqual(classes["chord_tree"]["primary_nonzero_scenarios"], 1)
        self.assertEqual(sum(x["scenario_count"] for x in classes.values()), 4)


if __name__ == "__main__":
    unittest.main()
