import importlib.util
import pathlib
import unittest

MODULE = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_2_component_size_dependence.py"
SPEC = importlib.util.spec_from_file_location("ah72", MODULE)
ah72 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah72)


class ComponentSizeDependenceTests(unittest.TestCase):
    def test_average_ranks_handle_ties(self):
        self.assertEqual(ah72.average_ranks([2, 1, 1, 3]), [3.0, 1.5, 1.5, 4.0])

    def test_correlation_detects_perfect_linear_relation(self):
        self.assertAlmostEqual(ah72.correlation([1, 2, 3], [2, 4, 6]), 1.0)

    def test_component_census_reconciles_and_reports_size_groups(self):
        components = []
        global_matrix = [[0, 0] for _ in range(30)]
        for root, c8 in [(10, 1), (20, 2), (30, 3), (40, 4)]:
            raw = 4 * c8
            components.append({
                "component_root": root,
                "C8_total": c8,
                "cells": [[0, str(raw)]],
            })
            global_matrix[0][0] += raw
        data = {
            "components_with_paths": 4,
            "joint_by_component_decompositions": components,
            "joint_global_30x2_decompositions": global_matrix,
        }
        result = ah72.analyze(data)
        self.assertEqual(result["status"], "validated")
        self.assertEqual(result["components_with_positive_C8"], 4)
        self.assertEqual(result["components_with_positive_local_MI"], 0)
        self.assertEqual(len(result["size_quartiles"]), 4)

    def test_rejects_nonreconciling_global_matrix(self):
        data = {
            "components_with_paths": 1,
            "joint_by_component_decompositions": [
                {"component_root": 1, "C8_total": 1, "cells": [[0, "4"]]}
            ],
            "joint_global_30x2_decompositions": [[0, 0] for _ in range(30)],
        }
        with self.assertRaises(ValueError):
            ah72.analyze(data)


if __name__ == "__main__":
    unittest.main()
