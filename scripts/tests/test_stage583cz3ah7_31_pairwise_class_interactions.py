import importlib.util,pathlib,unittest,math
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_31_pairwise_class_interactions.py"
s=importlib.util.spec_from_file_location("ah731",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH731Tests(unittest.TestCase):
 def row(self,r): return {"R":r}
 def test_additive_effect_has_zero_interaction(self):
  b,q,r=map(self.row,(1.0,0.8,1.25))
  qr=self.row(.8*1.25)
  self.assertAlmostEqual(m.interaction(b,q,r,qr),0.0,places=12)
 def test_nonadditive_effect_is_detected(self):
  b,q,r,qr=map(self.row,(1.0,0.8,1.25,1.5))
  self.assertAlmostEqual(m.interaction(b,q,r,qr),math.log2(1.5),places=12)
 def test_interaction_is_symmetric_in_exclusions(self):
  b,q,r,qr=map(self.row,(1.0,.9,1.1,1.2))
  self.assertAlmostEqual(m.interaction(b,q,r,qr),m.interaction(b,r,q,qr))
 def test_invalid_ratio_is_rejected(self):
  with self.assertRaises(ValueError):m.interaction(self.row(0),self.row(1),self.row(1),self.row(1))
 def test_two_class_pair_count(self):
  self.assertEqual(math.comb(22,2),231)
if __name__=="__main__":unittest.main()
