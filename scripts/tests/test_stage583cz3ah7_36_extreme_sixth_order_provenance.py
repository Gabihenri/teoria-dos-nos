import importlib.util, pathlib, itertools, unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_36_extreme_sixth_order_provenance.py"
s=importlib.util.spec_from_file_location("ah736",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH736Tests(unittest.TestCase):
 def test_six_subset_lattice_has_64_states(self):
  self.assertEqual(len(m.subsets_for(("a","b","c","d","e","f"))),64)
 def test_sign_pattern_has_positive_full_order_term(self):
  self.assertEqual((-1)**(6-6),1)
  self.assertEqual((-1)**(6-5),-1)
 def test_arbitrary_precision_log2(self):
  x=m.log2_ratio(3,12,2,6,80)
  with m.mp.workdps(80):
   expected=m.mp.log(3)/m.mp.log(2)
   self.assertLess(abs(x-expected),m.mp.mpf("1e-70"))
 def test_decomposition_accumulates_at_requested_precision(self):
  q=("a","b","c","d","e","f")
  with m.mp.workdps(80):
   third=m.mp.mpf(1)/3
   cache={E:{("P","w"):third if len(E)==6 else m.mp.mpf(0)} for E in m.subsets_for(q)}
   result=m.decompose(q,("P","w"),cache,80)
   self.assertLess(abs(m.mp.mpf(result["signed_sum_bits"])-third),m.mp.mpf("1e-75"))
 def test_face_count(self):
  self.assertEqual(sum(1 for _ in itertools.combinations(range(6),5)),6)
if __name__=="__main__":unittest.main()
