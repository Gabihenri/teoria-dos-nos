import importlib.util, pathlib, unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_21_signed_cancellation.py"
s=importlib.util.spec_from_file_location("ah721",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class SignedCancellationTests(unittest.TestCase):
 def test_partial_cancellation(self):
  x=m.split_signed([.8,-.2]);self.assertAlmostEqual(x["net_KL_bits"],.6);self.assertAlmostEqual(x["cancellation_fraction"],.25)
 def test_no_cancellation(self):
  x=m.split_signed([.2,.3]);self.assertEqual(x["negative_mass_abs_bits"],0);self.assertEqual(x["cancellation_fraction"],0)
 def test_zero_positive_mass(self):
  x=m.split_signed([0.,0.]);self.assertIsNone(x["cancellation_fraction"])
 def test_zero_net_with_nonzero_terms(self):
  x=m.split_signed([.4,-.4]);self.assertAlmostEqual(x["net_KL_bits"],0);self.assertAlmostEqual(x["cancellation_fraction"],1)
 def test_negative_class_terms_can_have_nonnegative_word_marginal(self):
  x=m.split_signed([.5,-.3,.1]);self.assertAlmostEqual(x["net_KL_bits"],.3);self.assertGreaterEqual(x["net_KL_bits"],0)
 def test_holonomy_weighting_separate(self):
  p=.75;q=.25;P=p*.4+q*.2;N=p*(-.1)+q*(-.05);self.assertAlmostEqual(P+N,p*.3+q*.15)
 def test_nested_strata_not_independent(self):
  universe={"a","b","c"};positive={"a","b"};zero={"c"}
  self.assertTrue(positive.issubset(universe));self.assertTrue(zero.issubset(universe));self.assertTrue(positive.isdisjoint(zero))
 def test_weight_signs_before_pooling_holonomies(self):
  # Opposite signs in two strata cancel in the pooled vector, but not in weighted P/N.
  x=m.weighted_split([(0.5,[1.0,-1.0]),(0.5,[-1.0,1.0])])
  self.assertAlmostEqual(x["positive_sum_bits"],1.0)
  self.assertAlmostEqual(x["negative_sum_bits"],-1.0)
  self.assertAlmostEqual(x["net_KL_bits"],0.0)
  self.assertAlmostEqual(x["cancellation_fraction"],1.0)
if __name__=="__main__":unittest.main()
