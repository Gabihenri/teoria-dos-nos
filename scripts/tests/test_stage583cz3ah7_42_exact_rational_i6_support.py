import importlib.util,pathlib,unittest
from fractions import Fraction
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_42_exact_rational_i6_support.py"
s=importlib.util.spec_from_file_location("ah742",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH742Tests(unittest.TestCase):
 def test_all_unit_ratios_give_exact_unit_product(self):
  q=("a","b","c","d","e","f")
  p=m.alternating_product([(E,Fraction(1,1)) for E in m.subsets(q)])
  self.assertEqual(p,Fraction(1,1))
 def test_pure_sixth_order_term(self):
  q=("a","b","c","d","e","f")
  ratios=[(E,Fraction(2,1) if len(E)==6 else Fraction(1,1)) for E in m.subsets(q)]
  self.assertEqual(m.alternating_product(ratios),Fraction(2,1))
 def test_fifth_order_term_cancels(self):
  q=("a","b","c","d","e","f");lower=set(q[:5])
  ratios=[(E,Fraction(3,2) if lower.issubset(E) else Fraction(1,1)) for E in m.subsets(q)]
  self.assertEqual(m.alternating_product(ratios),Fraction(1,1))
 def test_fraction_certificate_unit_is_one_over_one(self):
  c=m.fraction_certificate(Fraction(1,1),80)
  self.assertTrue(c["product_is_one"]);self.assertEqual(c["numerator"],"1");self.assertEqual(c["denominator"],"1")
 def test_fraction_reduction(self):
  self.assertEqual(Fraction(12,18),Fraction(2,3))
if __name__=="__main__":unittest.main()
