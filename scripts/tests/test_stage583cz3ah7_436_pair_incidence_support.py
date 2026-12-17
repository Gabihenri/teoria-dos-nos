import unittest

from scripts.verify_stage583cz3ah7_436_pair_incidence_support import support_structure


class TestPairIncidenceSupport(unittest.TestCase):
    def test_builds_components_and_counts_edge_incidence(self):
        profiles = [
            {"edges": [[0, 1], [0, 2]], "pair_type": "chord_tree"},
            {"edges": [[0, 1], [1, 3]], "pair_type": "chord_tree"},
            {"edges": [[4, 5], [5, 7]], "pair_type": "chord_tree"},
        ]
        result = support_structure(profiles)
        self.assertEqual(result["distinct_pairs"], 3)
        self.assertEqual(result["distinct_support_edges"], 6)
        self.assertEqual(result["support_graph_component_sizes"], [2, 2, 2])
        counts = {tuple(row["edge"]): row["pair_incidence"] for row in result["edge_incidence_counts"]}
        self.assertEqual(counts[(0, 1)], 2)
        self.assertEqual(counts[(0, 2)], 1)

    def test_tree_and_chord_incidences_use_baseline_tree(self):
        profiles = [
            {"edges": [[0, 1], [0, 2]], "pair_type": "chord_tree"},
            {"edges": [[0, 2], [2, 3]], "pair_type": "tree_tree"},
        ]
        result = support_structure(profiles)
        self.assertEqual(result["tree_edge_incidences"], 3)
        self.assertEqual(result["chord_incidences"], 1)
        self.assertEqual(result["maximum_edge_pair_degree"], 2)


if __name__ == "__main__":
    unittest.main()
