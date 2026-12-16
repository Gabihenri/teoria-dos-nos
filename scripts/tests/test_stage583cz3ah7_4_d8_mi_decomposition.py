import importlib.util
import pathlib
import unittest

MODULE = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_4_d8_mi_decomposition.py"
SPEC = importlib.util.spec_from_file_location("ah74", MODULE)
ah74 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah74)

class D8MIDecompositionTests(unittest.TestCase):
    def fixture(self):
        words = ah74.d8_classes()
        c1 = {"component_root": 1, "C8_total": 2, "cells": [[0, "4"], [3, "4"]]}
        c2 = {"component_root": 2, "C8_total": 2, "cells": [[0, "4"], [1, "4"]]}
        gm = [[0, 0] for _ in range(30)]
        for item in (c1, c2):
            for idx, raw in item["cells"]: gm[idx // 2][idx % 2] += int(raw)
        hist = [{"canonical_word": words[0], "cycles": "3"},
                {"canonical_word": words[1], "cycles": "1"}]
        return {"components_with_paths": 2, "joint_by_component_decompositions": [c1, c2],
                "joint_global_30x2_decompositions": gm, "provenance_word_dihedral_histogram": hist}

    def test_row_terms_sum_to_group_mi(self):
        result = ah74.analyze(self.fixture())
        self.assertEqual(result["status"], "validated")
        for group in result["groups"].values():
            self.assertAlmostEqual(group["row_contribution_sum_bits"],
                                   group["mutual_information_bits"], places=12)

    def test_rejects_matrix_mismatch(self):
        data = self.fixture()
        data["joint_global_30x2_decompositions"][0][0] += 1
        with self.assertRaises(ValueError): ah74.analyze(data)

    def test_row_contributions_nonnegative(self):
        m = [[0, 0] for _ in range(30)]
        m[0] = [4, 0]; m[1] = [0, 4]
        self.assertTrue(all(x >= -1e-14 for x in ah74.row_contributions(m)))

if __name__ == "__main__": unittest.main()
