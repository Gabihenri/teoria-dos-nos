import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_39_class_mass_normalization.py"
s=importlib.util.spec_from_file_location("ah739",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH739Tests(unittest.TestCase):
 def test_class_mass_product(self):
  self.assertEqual(m.class_mass(35,152886472),5351026520)
 def test_invalid_mass_rejected(self):
  with self.assertRaises(ValueError):m.class_mass(0,10)
 def test_ratio_precision(self):
  x=m.safe_ratio("0.125",5,80)
  self.assertEqual(x,"0.025")
 def test_zero_denominator_is_undefined(self):
  self.assertIsNone(m.safe_ratio("0.5",0,80))
 def test_zero_tolerance(self):
  self.assertTrue(abs(m.mp.mpf("1e-80"))<m.ZERO_TOL)
if __name__=="__main__":unittest.main()
