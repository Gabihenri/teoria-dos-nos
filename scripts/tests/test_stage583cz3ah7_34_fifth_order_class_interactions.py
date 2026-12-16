import importlib.util,pathlib,unittest,itertools,math
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_34_fifth_order_class_interactions.py"
s=importlib.util.spec_from_file_location("ah734",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH734Tests(unittest.TestCase):
 def subsets(self,q,fn):
  return {tuple(c):fn(set(c)) for k in range(6) for c in itertools.combinations(q,k)}
 def test_zero_for_models_of_order_at_most_four(self):
  q=("a","b","c","d","e")
  vals=self.subsets(q,lambda e: 2*len(e)+0.5*len(list(itertools.combinations(e,2)))+0.25*len(list(itertools.combinations(e,3)))+0.125*len(list(itertools.combinations(e,4))))
  self.assertAlmostEqual(m.fifth_order_from_subset_map(vals,q),0.0,places=12)
 def test_pure_five_way_residual(self):
  q=("a","b","c","d","e")
  vals=self.subsets(q,lambda e:0.625 if len(e)==5 else 0.0)
  self.assertAlmostEqual(m.fifth_order_from_subset_map(vals,q),0.625)
 def test_sign_and_constant_cancellation(self):
  q=("a","b","c","d","e")
  vals=self.subsets(q,lambda e:3.0+len(e))
  self.assertAlmostEqual(m.fifth_order_from_subset_map(vals,q),0.0,places=12)
 def test_missing_subset_rejected(self):
  q=("a","b","c","d","e");vals=self.subsets(q,lambda e:0.0);del vals[("a","b")]
  with self.assertRaises(ValueError):m.fifth_order_from_subset_map(vals,q)
 def test_quintuple_count(self):
  self.assertEqual(math.comb(22,5),26334)
if __name__=="__main__":unittest.main()
