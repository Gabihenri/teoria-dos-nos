import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_22_component_cancellation.py"
s=importlib.util.spec_from_file_location("ah722",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH722Tests(unittest.TestCase):
 def test_signed_split(self):
  z=m.signed([.8,-.2,0]);self.assertAlmostEqual(z["positive_bits"],.8);self.assertAlmostEqual(z["negative_bits"],-.2);self.assertAlmostEqual(z["net_bits"],.6)
 def test_fraction_is_null_without_positive_mass(self):
  self.assertIsNone(m.signed([0,-.1])["cancellation_fraction"])
 def test_fraction_one_for_exact_cancellation(self):
  self.assertAlmostEqual(m.signed([.4,-.4])["cancellation_fraction"],1)
 def test_zero_terms_are_neutral(self):
  z=m.signed([0,0]);self.assertEqual(z["positive_bits"],0);self.assertEqual(z["negative_bits"],0);self.assertIsNone(z["cancellation_fraction"])
if __name__=="__main__":unittest.main()
