import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_284_224set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7284",PATH); ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7284Tests(unittest.TestCase):
 def test_deficit_definition_at_boundary(self):
  m=224; self.assertEqual(ah.deficit(224,m),ah.C(m,224)-sum((223-r)*ah.C(m,r) for r in range(2,223)))
 def test_delta_identity(self):
  for m in range(224,324): self.assertEqual(ah.delta(m),ah.C(m,224)-ah.C(m,223)-sum(ah.C(m,r) for r in range(2,223)))
 def test_exhaustive_first_positive_threshold(self):
  self.assertTrue(all(ah.delta(m)<0 for m in range(224,669))); self.assertGreater(ah.delta(669),0)
  self.assertEqual(min(m for m in range(224,2000) if ah.delta(m)>0),669)
 def test_normalized_identity_includes_subtracted_one(self):
  for m in range(224,244):
   self.assertEqual(224*ah.delta(m),(m-447)*ah.C(m,223)-224*sum(ah.C(m,r) for r in range(2,223)))
 def test_normalized_monotonicity_exact_cross_products(self):
  for m in range(669,685): self.assertGreater(ah.delta(m+1)*ah.C(m,223),ah.delta(m)*ah.C(m+1,223))
 def test_conditional_bound_domain(self):
  self.assertGreater(ah.conditional_bound(669),0)
  with self.assertRaises(ValueError): ah.conditional_bound(668)
if __name__=="__main__": unittest.main()
