import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_288_optimal_structural_deficit.py"
S=importlib.util.spec_from_file_location("ah7288",P);ah=importlib.util.module_from_spec(S);S.loader.exec_module(ah)
class AH7288Tests(unittest.TestCase):
 def test_structural_level_counting_bound(self):
  self.assertEqual(ah.generated_level_bound(10,6,4,2,5,3),2+ah.C(5,2)+ah.C(3,3))
  with self.assertRaises(ValueError): ah.generated_level_bound(10,6,3,2,11,3)
 def test_deficit_difference_identity(self):
  for m in range(3,80):
   for k in range(3,m+1):
    self.assertEqual(ah.delta(k,m),ah.C(m,k)-ah.C(m,k-1)-sum(ah.C(m,r) for r in range(2,k-1)))
 def test_optimal_level_exhaustive(self):
  for m in range(3,251):
   k=ah.optimal_level(m)
   ds=[ah.deficit(j,m) for j in range(2,m+1)]
   best=max(ds)
   winners=[j for j,d in enumerate(ds,start=2) if d==best]
   self.assertIn(k,winners)
   self.assertEqual(winners,[2,3] if m==5 else [k])
 def test_sign_rule_from_threshold_theorem(self):
  for m in range(3,100):
   for k in range(3,m+1):
    d=ah.delta(k,m)
    if m>=3*k-3:self.assertGreater(d,0)
    else:self.assertLessEqual(d,0)
 def test_known_parameter_recovery(self):
  for m,k in [(183,62),(303,102),(483,162),(603,202),(669,224),(672,225)]:
   self.assertEqual(ah.optimal_level(m),k)
   self.assertEqual(ah.structural_bound(m)["optimal_k"],k)
 def test_combined_bound_dominates_branches(self):
  for m in range(3,40):
   b=ah.structural_bound(m)
   self.assertEqual(b["combined_upper_bound"],max(b["no_singleton_union_upper_bound"],b["singleton_union_upper_bound"]))
 def test_audit_scope(self):
  r=ah.audit(30)
  self.assertEqual(r["finite_audit"]["max_m"],30)
  self.assertIn("no equality classification",r["scope"])
if __name__=="__main__":unittest.main()
