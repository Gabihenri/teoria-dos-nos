import importlib.util,pathlib,unittest,math
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_29_boundary_transition_decomposition.py"
s=importlib.util.spec_from_file_location("ah729",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH729Tests(unittest.TestCase):
 def test_exact_log_decomposition(self):
  before=1.08;N0,N1=100,90;nw0,nw1=50,48
  after=before*(N1/N0)*(nw0/nw1)
  d=m.decompose({"R":before},{"R":after},N0,N1,[nw0],[nw1],0)
  self.assertAlmostEqual(d["delta_log2_R"],math.log2(after)-math.log2(before))
  self.assertAlmostEqual(d["delta_log2_R"],d["global_total_term_bits"]+d["global_word_marginal_term_bits"])
 def test_word_marginal_can_dominate(self):
  N0,N1,nw0,nw1=100,95,50,42
  after=.90*(N1/N0)*(nw0/nw1)
  d=m.decompose({"R":.90},{"R":after},N0,N1,[nw0],[nw1],0)
  self.assertGreater(d["word_term_abs_share"],.5)
 def test_total_mass_can_be_only_driver(self):
  after=.90*(95/100)
  d=m.decompose({"R":.90},{"R":after},100,95,[50],[50],0)
  self.assertAlmostEqual(d["global_word_marginal_term_bits"],0)
  self.assertAlmostEqual(d["delta_log2_R"],d["global_total_term_bits"])
 def test_boundary_classifier_uses_absolute_log2(self):
  self.assertTrue(m.near({"R":1.05,"distance_bits":abs(math.log2(1.05))}))
  self.assertFalse(m.near({"R":1.08,"distance_bits":abs(math.log2(1.08))}))
 def test_decomposition_rejects_undefined_ratios(self):
  with self.assertRaises(ValueError):m.decompose({"R":0},{"R":1},100,90,[5],[4],0)
if __name__=="__main__":unittest.main()
