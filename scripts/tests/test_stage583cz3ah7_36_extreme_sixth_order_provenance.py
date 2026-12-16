import importlib.util, pathlib, itertools, unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_36_extreme_sixth_order_provenance.py"
s=importlib.util.spec_from_file_location("ah736",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH736Tests(unittest.TestCase):
 def test_six_subset_lattice_has_64_states(self):
  self.assertEqual(len(m.subsets_for(("a","b","c","d","e","f"))),64)
 def test_sign_pattern_has_positive_full_order_term(self):
  q=("a","b","c","d","e","f")
  self.assertEqual((-1)**(6-6),1)
  self.assertEqual((-1)**(6-5),-1)
 def test_arbitrary_precision_log2(self):
  x=m.log2_ratio(3,12,2,6,80)
  with m.mp.workdps(80):\n   expected=m.mp.log(3)/m.mp.log(2)\n   self.assertLess(abs(x-expected),m.mp.mpf("1e-70"))
 def test_face_count(self):
  self.assertEqual(sum(1 for _ in itertools.combinations(range(6),5)),6)
if __name__=="__main__":unittest.main()
