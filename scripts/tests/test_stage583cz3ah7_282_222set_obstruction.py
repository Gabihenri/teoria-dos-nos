import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_282_222set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7282",PATH); ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7282Tests(unittest.TestCase):
 def test_deficit_definition_at_boundary(self):
  m=222; self.assertEqual(ah.deficit(222,m),ah.C(m,222)-sum((221-r)*ah.C(m,r) for r in range(2,221)))
 def test_delta_identity(self):
  for m in range(222,322): self.assertEqual(ah.delta(m),ah.C(m,222)-ah.C(m,221)-sum(ah.C(m,r) for r in range(2,221)))
 def test_exhaustive_first_positive_threshold(self):
  self.assertTrue(all(ah.delta(m)<0 for m in range(222,663))); self.assertGreater(ah.delta(663),0)
  self.assertEqual(min(m for m in range(222,2000) if ah.delta(m)>0),663)
 def test_normalized_monotonicity_exact_cross_products(self):
  for m in range(663,679): self.assertGreater(ah.delta(m+1)*ah.C(m,221),ah.delta(m)*ah.C(m+1,221))
 def test_conditional_bound_domain(self):
  self.assertGreater(ah.conditional_bound(663),0)
  with self.assertRaises(ValueError): ah.conditional_bound(662)
if __name__=="__main__": unittest.main()
