import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_502_orbit_information_bound import verify

class TestAH502OrbitInformationBound(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_independent_scalar_count(self):
        self.assertEqual(self.result["independent_multiplicity_scalars"], 183)
        self.assertEqual(self.result["original_scalar_entries"], 348)

    def test_reduction(self):
        self.assertEqual(self.result["scalar_entry_reduction"], 165)

    def test_bound_is_conditional(self):
        self.assertIn("independently", self.result["assumption"])

if __name__ == "__main__":
    unittest.main()
