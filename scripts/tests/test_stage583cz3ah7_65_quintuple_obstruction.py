import importlib.util,pathlib,unittest,math
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_65_quintuple_obstruction.py"
S=importlib.util.spec_from_file_location("ah765",P);ah=importlib.util.module_from_spec(S);S.loader.exec_module(ah)
class AH765(unittest.TestCase):
 def test_minimal_five_set_generators(self):
  self.assertEqual(ah.generated_5sets_upper_bound(4,0,0),1)
  self.assertEqual(ah.generated_5sets_upper_bound(3,2,1),math.comb(6,2)+math.comb(6,3))
 def test_missing_level_inequality_parameter_grid(self):
  for m in range(5,17):
   for q in range(m+1):
    for t in range(m-q+1):
     for u in range(m-q-t+1):
      for v in range(m-q-t-u+1):
       self.assertGreaterEqual(ah.missing_levels_lower_bound(m,q,t,u,v),
                               ah.no_singleton_deficit(m))
 def test_threshold_from_twelve(self):
  for m in range(12,51):
   self.assertGreaterEqual(ah.no_singleton_deficit(m),
                           math.comb(m,4)-math.comb(m,2))
 def test_values(self):
  self.assertEqual([ah.universal_upper_bound(m) for m in range(12,17)],
                   [3656,7347,14928,30430,61968])
 def test_audit(self):
  self.assertEqual(len(ah.audit_parameters(20)),16)
if __name__=="__main__":unittest.main()
