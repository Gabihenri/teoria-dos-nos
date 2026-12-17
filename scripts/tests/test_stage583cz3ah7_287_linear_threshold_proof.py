import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_287_linear_threshold_proof.py"
SPEC=importlib.util.spec_from_file_location("ah7287",PATH); ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7287Tests(unittest.TestCase):
 def test_exact_base_cases(self):
  expected=[(3,0,5),(4,-14,6),(5,-88,11),(6,-455,77),(7,-2312,663),(8,-11989,5072),(9,-63756,35903),(10,-346775,243789),(11,-1922236,1618229)]
  actual=[(x["k"],x["delta_left"],x["delta_right"]) for x in ah.finite_base_cases()]
  self.assertEqual(actual,expected)
 def test_left_tail_induction_base(self):
  self.assertGreater(2**9*3*21,4*12*23*25)
 def test_induction_polynomial_positive(self):
  for k in range(12,10001): self.assertGreater(ah.induction_gap_numerator(k),0)
 def test_right_bound_polynomial_positive(self):
  for k in range(8,10001): self.assertGreater(ah.right_gap_numerator(k),0)
 def test_left_correction_gap_positive(self):
  for k in range(12,10001):
   n,d=ah.left_correction_bound(k); self.assertGreater(n,0); self.assertGreater(d,0)
 def test_endpoint_signs_beyond_base_cases(self):
  # Independent exact spot checks; the all-k proof is the inequality argument in the diary.
  for k in (12,13,20,50,100,225,500,1000):
   self.assertLess(ah.delta(k,3*k-4),0)
   self.assertGreater(ah.delta(k,3*k-3),0)
 def test_normalized_identity(self):
  for k in (3,4,5,12,50,225):
   for m in (k,3*k-4,3*k-3):
    lhs=k*ah.delta(k,m)
    rhs=(m-2*k+1)*ah.C(m,k-1)-k*sum(ah.C(m,r) for r in range(2,k-1))
    self.assertEqual(lhs,rhs)
 def test_audit_scope(self):
  result=ah.audit()
  self.assertIn("For every integer k>=3",result["theorem"])
  self.assertIn("does not prove extension",result["scope"])
if __name__=="__main__": unittest.main()
