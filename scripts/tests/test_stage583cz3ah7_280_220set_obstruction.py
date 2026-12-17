import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_280_220set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7280",PATH); ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7280Tests(unittest.TestCase):
 def test_deficit_definition_at_boundary(self):
  m=220; self.assertEqual(ah.deficit(220,m),ah.C(m,220)-sum((219-r)*ah.C(m,r) for r in range(2,219)))
 def test_delta_identity(self):
  for m in range(220,320): self.assertEqual(ah.delta(m),ah.C(m,220)-ah.C(m,219)-sum(ah.C(m,r) for r in range(2,219)))
 def test_exhaustive_first_positive_threshold(self):
  self.assertTrue(all(ah.delta(m)<0 for m in range(220,657))); self.assertGreater(ah.delta(657),0)
  self.assertEqual(min(m for m in range(220,2000) if ah.delta(m)>0),657)
 def test_normalized_monotonicity_exact_cross_products(self):
  for m in range(657,673): self.assertGreater(ah.delta(m+1)*ah.C(m,219),ah.delta(m)*ah.C(m+1,219))
 def test_conditional_bound_domain(self):
  self.assertGreater(ah.conditional_bound(657),0)
  with self.assertRaises(ValueError): ah.conditional_bound(656)
if __name__=="__main__": unittest.main()
