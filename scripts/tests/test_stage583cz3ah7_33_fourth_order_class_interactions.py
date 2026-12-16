import importlib.util,pathlib,unittest,itertools,math
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_33_fourth_order_class_interactions.py"
s=importlib.util.spec_from_file_location("ah733",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH733Tests(unittest.TestCase):
 def subsets(self,q,fn):
  return {tuple(c):fn(set(c)) for k in range(5) for c in itertools.combinations(q,k)}
 def test_zero_for_models_of_order_at_most_three(self):
  q=("a","b","c","d")
  vals=self.subsets(q,lambda e: 2*len(e)+sum(1 for x,y in itertools.combinations(sorted(e),2) if x<y)+0.25*len(list(itertools.combinations(e,3))))
  self.assertAlmostEqual(m.fourth_order_from_subset_map(vals,q),0.0,places=12)
 def test_pure_four_way_residual(self):
  q=("a","b","c","d")
  vals=self.subsets(q,lambda e:0.625 if len(e)==4 else 0.0)
  self.assertAlmostEqual(m.fourth_order_from_subset_map(vals,q),0.625)
 def test_inclusion_exclusion_signs(self):
  q=("a","b","c","d")
  vals=self.subsets(q,lambda e:float(len(e)))
  self.assertAlmostEqual(m.fourth_order_from_subset_map(vals,q),0.0)
 def test_missing_subset_rejected(self):
  q=("a","b","c","d");vals=self.subsets(q,lambda e:0.0);del vals[("a","b")]
  with self.assertRaises(ValueError):m.fourth_order_from_subset_map(vals,q)
 def test_quadruple_count(self):
  self.assertEqual(math.comb(22,4),7315)
if __name__=="__main__":unittest.main()
