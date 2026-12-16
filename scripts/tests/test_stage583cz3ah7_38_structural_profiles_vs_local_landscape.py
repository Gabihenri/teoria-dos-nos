import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_38_structural_profiles_vs_local_landscape.py"
s=importlib.util.spec_from_file_location("ah738",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH738Tests(unittest.TestCase):
 def test_rank_ties_use_average_rank(self):
  self.assertEqual(m.ranks([1,1,3]),[1.5,1.5,3.0])
 def test_perfect_pearson(self):
  self.assertAlmostEqual(m.pearson([1,2,3],[2,4,6]),1.0)
 def test_constant_feature_has_no_correlation(self):
  self.assertIsNone(m.pearson([1,1,1],[2,3,4]))
 def test_entropy_uniform_binary(self):
  self.assertAlmostEqual(m.entropy_from_mass([5,5]),1.0)
 def test_entropy_degenerate(self):
  self.assertEqual(m.entropy_from_mass([10,0]),0.0)
if __name__=="__main__":unittest.main()
