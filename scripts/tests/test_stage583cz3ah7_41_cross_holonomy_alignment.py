import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_41_cross_holonomy_alignment.py"
s=importlib.util.spec_from_file_location("ah741",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH741Tests(unittest.TestCase):
 def test_pearson_perfect(self):
  with m.mp.workdps(80):self.assertAlmostEqual(float(m.pearson([m.mp.mpf(1),m.mp.mpf(2)],[m.mp.mpf(2),m.mp.mpf(4)])),1.0)
 def test_rank_average_ties(self):
  self.assertEqual([float(x) for x in m.rank_average([1,1,3])],[1.5,1.5,3.0])
 def test_proportionality_exact(self):
  with m.mp.workdps(80):
   z=m.proportionality([m.mp.mpf(1),m.mp.mpf(2)],[m.mp.mpf(3),m.mp.mpf(6)])
   self.assertLess(abs(m.mp.mpf(z["scale"])-3),m.mp.mpf("1e-70"))
   self.assertLess(abs(m.mp.mpf(z["relative_residual"])),m.mp.mpf("1e-70"))
 def test_zero_vector_returns_undefined_scale(self):
  z=m.proportionality([m.mp.mpf(0),m.mp.mpf(0)],[m.mp.mpf(1),m.mp.mpf(2)])
  self.assertIsNone(z["scale"])
if __name__=="__main__":unittest.main()
