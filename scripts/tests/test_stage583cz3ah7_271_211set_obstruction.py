import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_271_211set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7271",PATH); ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7271Tests(unittest.TestCase):
 def test_deficit_definition_at_boundary(self):
  m=211; expected=ah.C(m,211)-sum((210-r)*ah.C(m,r) for r in range(2,210)); self.assertEqual(ah.deficit(211,m),expected)
 def test_delta_identity(self):
  for m in range(211,311):
   self.assertEqual(ah.delta(m),ah.C(m,211)-ah.C(m,210)-sum(ah.C(m,r) for r in range(2,210)))
 def test_exhaustive_first_positive_threshold(self):
  self.assertTrue(all(ah.delta(m)<0 for m in range(211,630))); self.assertGreater(ah.delta(630),0); self.assertEqual(min(m for m in range(211,2000) if ah.delta(m)>0),630)
 def test_normalized_monotonicity_exact_cross_products(self):
  for m in range(630,646): self.assertGreater(ah.delta(m+1)*ah.C(m,209),ah.delta(m)*ah.C(m+1,209))
 def test_conditional_bound_domain(self):
  self.assertGreater(ah.conditional_bound(630),0)
  with self.assertRaises(ValueError): ah.conditional_bound(629)
if __name__=="__main__": unittest.main()
