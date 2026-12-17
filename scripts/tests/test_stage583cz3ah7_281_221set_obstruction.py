import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_281_221set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7281",PATH); ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7281Tests(unittest.TestCase):
 def test_deficit_definition_at_boundary(self):
  m=221; self.assertEqual(ah.deficit(221,m),ah.C(m,221)-sum((220-r)*ah.C(m,r) for r in range(2,220)))
 def test_delta_identity(self):
  for m in range(221,321): self.assertEqual(ah.delta(m),ah.C(m,221)-ah.C(m,220)-sum(ah.C(m,r) for r in range(2,220)))
 def test_exhaustive_first_positive_threshold(self):
  self.assertTrue(all(ah.delta(m)<0 for m in range(221,660))); self.assertGreater(ah.delta(660),0)
  self.assertEqual(min(m for m in range(221,2000) if ah.delta(m)>0),660)
 def test_normalized_monotonicity_exact_cross_products(self):
  for m in range(660,676): self.assertGreater(ah.delta(m+1)*ah.C(m,220),ah.delta(m)*ah.C(m+1,220))
 def test_conditional_bound_domain(self):
  self.assertGreater(ah.conditional_bound(660),0)
  with self.assertRaises(ValueError): ah.conditional_bound(659)
if __name__=="__main__": unittest.main()
