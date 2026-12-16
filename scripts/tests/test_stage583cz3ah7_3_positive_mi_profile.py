import importlib.util
import pathlib
import unittest

MODULE = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_3_positive_mi_profile.py"
SPEC = importlib.util.spec_from_file_location("ah73", MODULE)
ah73 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah73)

class PositiveMIProfileTests(unittest.TestCase):
    def fixture(self):
        words = ah73.d8_classes()
        global_m = [[0, 0] for _ in range(30)]
        c1 = {"component_root": 1, "C8_total": 2, "cells": [[0, "4"], [3, "4"]]}
        c2 = {"component_root": 2, "C8_total": 2, "cells": [[0, "4"], [1, "4"]]}
        for item in (c1, c2):
            for idx, raw in item["cells"]:
                global_m[idx // 2][idx % 2] += int(raw)
        hist = [{"canonical_word": words[0], "cycles": "3"},
                {"canonical_word": words[1], "cycles": "1"}]
        return {"components_with_paths": 2, "joint_by_component_decompositions": [c1, c2],
                "joint_global_30x2_decompositions": global_m,
                "provenance_word_dihedral_histogram": hist}

    def test_partition_reconciles_and_reports_word_profile(self):
        result = ah73.analyze(self.fixture())
        self.assertEqual(result["status"], "validated")
        self.assertEqual(result["components_with_positive_local_MI"], 1)
        self.assertEqual(result["positive_group_raw_decompositions"] +
                         result["complement_group_raw_decompositions"], 16)
        self.assertEqual(len(result["D8_class_profile"]), 30)
        self.assertEqual(len(result["cell_profile_30x2"]), 60)

    def test_rejects_bad_global_reconciliation(self):
        data = self.fixture()
        data["joint_global_30x2_decompositions"][0][0] += 1
        with self.assertRaises(ValueError): ah73.analyze(data)

    def test_rejects_wrong_d8_order(self):
        data = self.fixture()
        data["provenance_word_dihedral_histogram"] = []
        with self.assertRaises(ValueError): ah73.analyze(data)

if __name__ == "__main__": unittest.main()
