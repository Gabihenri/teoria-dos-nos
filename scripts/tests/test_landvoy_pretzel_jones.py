import unittest

from scripts.verify_landvoy_pretzel_jones import landvoy_difference


class LandvoyPretzelJonesTest(unittest.TestCase):
    def test_minus_three_specialization_is_nonzero(self):
        self.assertEqual(
            landvoy_difference(-3),
            {
                0: -1, 4: -1, 12: 1, 16: 2, 20: 2,
                28: -1, 36: -2, 40: -2, 48: 1, 52: 1,
            },
        )

    def test_specialization_has_multiple_terms(self):
        self.assertGreater(len(landvoy_difference(-3)), 1)

    def test_c_minus_one_is_the_exception_in_the_proposition(self):
        # The paper's proposition excludes c=-1 because P(-1,1,3) is trivial.
        # This test only records the exact equation's equality case.
        self.assertEqual(landvoy_difference(-1), {})

    def test_negative_odd_examples_below_minus_one_are_nonzero(self):
        for c in (-3, -5, -7, -9):
            with self.subTest(c=c):
                self.assertTrue(landvoy_difference(c))


if __name__ == "__main__":
    unittest.main()
