import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_60_cycle_extremizers.py"
S=importlib.util.spec_from_file_location("ah760",P);ah=importlib.util.module_from_spec(S);S.loader.exec_module(ah)
class AH760(unittest.TestCase):
 def test_3x3_isomorphism_classes(self):
  r=ah.extremal_isomorphism_census(3,3)
  self.assertEqual((r["maximum_mu"],r["labelled_maximizers"]),(5,78))
  self.assertEqual(sorted(x["labelled_copies"] for x in r["isomorphism_classes"]),[6,18,18,36])
 def test_4x4_single_cycle_class(self):
  r=ah.extremal_isomorphism_census(4,4)
  self.assertEqual((r["maximum_mu"],r["labelled_maximizers"]),(10,72))
  self.assertEqual(len(r["isomorphism_classes"]),1)
  self.assertEqual(len(r["isomorphism_classes"][0]["canonical_edges"]),8)
 def test_cycle_formula_against_direct_count(self):
  for n in range(4,22,2):
   self.assertEqual(ah.cycle_formula(n),ah.cycle_direct(n))
 def test_initial_cycle_values(self):
  self.assertEqual([ah.cycle_formula(n) for n in (4,6,8,10,12)],[2,5,10,17,29])
 def test_cycle_formula_domain(self):
  with self.assertRaises(ValueError):ah.cycle_formula(7)
if __name__=="__main__":unittest.main()
