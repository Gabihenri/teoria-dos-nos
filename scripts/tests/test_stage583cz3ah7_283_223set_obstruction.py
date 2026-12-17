import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_283_223set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7283",PATH); ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7283Tests(unittest.TestCase):
 def test_deficit_definition_at_boundary(self):
  m=223; self.assertEqual(ah.deficit(223,m),ah.C(m,223)-sum((222-r)*ah.C(m,r) for r in range(2,222)))
 def test_delta_identity(self):
  for m in range(223,323): self.assertEqual(ah.delta(m),ah.C(m,223)-ah.C(m,222)-sum(ah.C(m,r) for r in range(2,222)))
 def test_exhaustive_first_positive_threshold(self):
  self.assertTrue(all(ah.delta(m)<0 for m in range(223,666))); self.assertGreater(ah.delta(666),0)
  self.assertEqual(min(m for m in range(223,2000) if ah.delta(m)>0),666)
 def test_normalized_monotonicity_exact_cross_products(self):
  for m in range(666,682): self.assertGreater(ah.delta(m+1)*ah.C(m,222),ah.delta(m)*ah.C(m+1,222))
 def test_conditional_bound_domain(self):
  self.assertGreater(ah.conditional_bound(666),0)
  with self.assertRaises(ValueError): ah.conditional_bound(665)
if __name__=="__main__": unittest.main()
