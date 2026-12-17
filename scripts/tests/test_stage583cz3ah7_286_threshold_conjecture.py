import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_286_threshold_conjecture.py"
SPEC=importlib.util.spec_from_file_location("ah7286",PATH); ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7286Tests(unittest.TestCase):
 def test_candidate_endpoint_signs_k_3_to_500(self):
  for k in range(3,501):
   self.assertLessEqual(ah.delta(k,3*k-4),0,(k,"left"))
   self.assertGreater(ah.delta(k,3*k-3),0,(k,"right"))
 def test_normalized_identity(self):
  for k in (3,4,5,10,50,100,225,500):
   for m in (k,3*k-4,3*k-3):
    self.assertEqual(ah.normalized_identity_residual(k,m),0)
 def test_ratio_monotonicity_cross_products(self):
  for k in (4,5,10,50,225,500):
   for m in (k,3*k-4,3*k-3,3*k+10):
    if m>=k:
     self.assertGreater(ah.delta(k,m+1)*ah.C(m,k-1),ah.delta(k,m)*ah.C(m+1,k-1))
 def test_k3_boundary_zero(self):
  self.assertEqual(ah.delta(3,5),0); self.assertGreater(ah.delta(3,6),0)
 def test_audit_scope(self):
  result=ah.audit(3,25)
  self.assertEqual(result["tested_cases"],23)
  self.assertIn("remain conjectural",result["status"])
if __name__=="__main__": unittest.main()
