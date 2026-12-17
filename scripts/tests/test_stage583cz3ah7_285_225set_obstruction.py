import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_285_225set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7285",PATH); ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7285Tests(unittest.TestCase):
 def test_deficit_definition_at_boundary(self):
  m=225; self.assertEqual(ah.deficit(225,m),ah.C(m,225)-sum((224-r)*ah.C(m,r) for r in range(2,224)))
 def test_delta_identity(self):
  for m in range(225,325): self.assertEqual(ah.delta(m),ah.C(m,225)-ah.C(m,224)-sum(ah.C(m,r) for r in range(2,224)))
 def test_exhaustive_first_positive_threshold(self):
  self.assertTrue(all(ah.delta(m)<0 for m in range(225,672))); self.assertGreater(ah.delta(672),0)
  self.assertEqual(min(m for m in range(225,2500) if ah.delta(m)>0),672)
 def test_normalized_identity_includes_subtracted_one(self):
  for m in range(225,245):
   self.assertEqual(225*ah.delta(m),(m-449)*ah.C(m,224)-225*sum(ah.C(m,r) for r in range(2,224)))
 def test_normalized_monotonicity_exact_cross_products(self):
  for m in range(672,688): self.assertGreater(ah.delta(m+1)*ah.C(m,224),ah.delta(m)*ah.C(m+1,224))
 def test_conditional_bound_domain(self):
  self.assertGreater(ah.conditional_bound(672),0)
  with self.assertRaises(ValueError): ah.conditional_bound(671)
if __name__=="__main__": unittest.main()
