import importlib.util
import math
import pathlib
import unittest

MODULE = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_joint_census.py"
SPEC = importlib.util.spec_from_file_location("ah7", MODULE)
ah7 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah7)


class JointCensusTests(unittest.TestCase):
    def test_all_256_words_partition_into_30_d8_classes(self):
        classes = {ah7.dense_d8(word) for word in range(256)}
        self.assertEqual(len(classes), 30)
        self.assertEqual(classes, set(range(30)))

    def test_independent_uniform_synthetic_table_has_zero_mi(self):
        matrix = [[10, 10] for _ in range(30)]
        result = ah7.analyze_matrix(matrix)
        self.assertEqual(result["total"], 600)
        self.assertAlmostEqual(result["mutual_information_bits"], 0.0, places=12)
        self.assertAlmostEqual(result["entropy_holonomy_bits"], 1.0, places=12)

    def test_perfect_binary_association_has_one_bit_mi(self):
        matrix = [[10, 0], [0, 10]] + [[0, 0] for _ in range(28)]
        result = ah7.analyze_matrix(matrix)
        self.assertAlmostEqual(result["mutual_information_bits"], 1.0, places=12)
        self.assertAlmostEqual(
            result["mutual_information_normalized_by_min_entropy"], 1.0, places=12
        )

    def test_rejects_bad_shape_and_negative_cells(self):
        with self.assertRaises(ValueError):
            ah7.analyze_matrix([[1, 2]])
        with self.assertRaises(ValueError):
            ah7.analyze_matrix([[-1, 2]] + [[0, 0] for _ in range(29)])


if __name__ == "__main__":
    unittest.main()
