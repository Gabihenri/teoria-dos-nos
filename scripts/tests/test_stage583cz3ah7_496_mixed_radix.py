import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_496_mixed_radix import encode_mixed, decode_mixed, verify


class TestAH496MixedRadix(unittest.TestCase):
    def test_round_trip_nonuniform_bounds(self):
        bounds = (2, 0, 4, 1)
        for a in range(3):
            for b in range(1):
                for c in range(5):
                    for d in range(2):
                        vector = (a, b, c, d)
                        self.assertEqual(decode_mixed(encode_mixed(vector, bounds), bounds), vector)

    def test_dimension_one(self):
        for x in range(7):
            self.assertEqual(decode_mixed(encode_mixed((x,), (6,)), (6,)), (x,))

    def test_rejects_invalid_inputs(self):
        with self.assertRaises(ValueError):
            encode_mixed((3, 0), (2, 4))
        with self.assertRaises(ValueError):
            encode_mixed((1,), (1, 2))
        with self.assertRaises(ValueError):
            decode_mixed(6, (1, 1))

    def test_full_verification(self):
        result = verify()
        self.assertTrue(result["all_round_trips_exact"])
        self.assertTrue(result["all_code_images_are_contiguous"])
        self.assertEqual(result["ah495_specialization_codes"], 100)


if __name__ == "__main__":
    unittest.main()
