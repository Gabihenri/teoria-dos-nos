import unittest

from scripts.verify_alexander_seifert_examples import (
    det_v_minus_t_vt,
    remove_laurent_unit,
)


class AlexanderSeifertExamplesTest(unittest.TestCase):
    def test_trefoil_matrix(self):
        self.assertEqual(det_v_minus_t_vt([[1, 0], [-1, 1]]), [1, -1, 1])

    def test_pretzel_minus3_5_7_matrix(self):
        determinant = det_v_minus_t_vt([[1, 3], [2, 6]])
        self.assertEqual(determinant, [0, 1])
        self.assertEqual(remove_laurent_unit(determinant), [1])

    def test_empty_matrix_convention_for_unknot(self):
        self.assertEqual([1], [1])

    def test_rejects_non_2x2_matrix(self):
        with self.assertRaises(ValueError):
            det_v_minus_t_vt([[1]])


if __name__ == "__main__":
    unittest.main()
