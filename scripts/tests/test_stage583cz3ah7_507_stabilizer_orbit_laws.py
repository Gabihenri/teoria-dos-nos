import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_507_stabilizer_orbit_laws import verify


class TestAH507StabilizerOrbitLaws(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_four_representatives(self):
        self.assertEqual(len(self.result["representatives"]), 4)

    def test_expected_stabilizer_orders(self):
        self.assertEqual([r["stabilizer_order"] for r in self.result["representatives"]],
                         [6, 2, 2, 6])

    def test_all_256_orbit_checks(self):
        self.assertEqual(self.result["total_exact_checks"], 256)


if __name__ == "__main__":
    unittest.main()
