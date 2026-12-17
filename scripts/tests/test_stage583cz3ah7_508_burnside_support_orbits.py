import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_508_burnside_support_orbits import verify


class TestAH508BurnsideSupportOrbits(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_burnside_matches_canonical_orbits(self):
        self.assertTrue(self.result["exact_burnside_match"])
        for row in self.result["representatives"]:
            self.assertEqual(row["burnside_orbit_count"], row["canonical_orbit_count"])

    def test_total_reproduces_ah506(self):
        self.assertEqual(self.result["total_ah506_stabilizer_orbits"], 187)

    def test_input_support_matches_ah505(self):
        self.assertEqual(self.result["total_ah505_representative_terms"], 486)

    def test_four_representatives(self):
        self.assertEqual(len(self.result["representatives"]), 4)


if __name__ == "__main__":
    unittest.main()
