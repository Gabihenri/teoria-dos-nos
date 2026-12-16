import importlib.util,pathlib,unittest,math,itertools
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_32_third_order_class_interactions.py"
s=importlib.util.spec_from_file_location("ah732",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH732Tests(unittest.TestCase):
 def test_zero_for_additive_three_factor_model(self):
  f=lambda x: math.log2(x)
  base=f(1);q=f(.8);r=f(1.25);ss=f(1.5)
  qr=f(.8*1.25);qs=f(.8*1.5);rs=f(1.25*1.5);qrs=f(.8*1.25*1.5)
  self.assertAlmostEqual(m.third_order(base,q,r,ss,qr,qs,rs,qrs),0,places=12)
 def test_pure_third_order_residual(self):
  # Seven lower-order terms are zero; only the joint state differs.
  self.assertAlmostEqual(m.third_order(0,0,0,0,0,0,0,0.375),0.375)
 def test_inclusion_exclusion_signs(self):
  vals=(1.0,2.0,3.0,4.0,5.0,6.0,7.0,8.0)
  expected=8-5-6-7+2+3+4-1
  self.assertEqual(m.third_order(*vals),expected)
 def test_nonfinite_values_rejected(self):
  with self.assertRaises(ValueError):m.third_order(0,0,0,0,0,0,float("nan"),0)
 def test_triple_count(self):
  self.assertEqual(math.comb(22,3),1540)
if __name__=="__main__":unittest.main()
