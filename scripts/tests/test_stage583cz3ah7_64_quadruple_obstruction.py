import importlib.util,pathlib,unittest,math
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_64_quadruple_obstruction.py"
S=importlib.util.spec_from_file_location("ah764",P);ah=importlib.util.module_from_spec(S);S.loader.exec_module(ah)
class AH764(unittest.TestCase):
 def test_quadruple_generation_bound(self):
  self.assertEqual(ah.generated_quadruples_upper_bound(4,2,1),1+6+8+1+4)
  self.assertEqual(ah.generated_quadruples_upper_bound(9,0,0),math.comb(9,3))
 def test_missing_level_bound_all_parameters(self):
  for m in range(4,31):
   target=math.comb(m,4)-math.comb(m,2)
   for q in range(m+1):
    for t in range(m-q+1):
     for u in range(m-q-t+1):
      self.assertGreaterEqual(ah.missing_levels_lower_bound(m,q,t,u),target)
 def test_new_bound_improves_triple_bound_from_nine(self):
  for m in range(9,41):
   self.assertGreaterEqual(math.comb(m,4)-math.comb(m,2),math.comb(m,3))
   self.assertLessEqual(ah.no_singleton_upper_bound(m),2**m-math.comb(m,3))
 def test_universal_values(self):
  self.assertEqual([ah.universal_upper_bound(m) for m in range(9,15)],
                   [422,859,1773,3667,7568,15484])
 def test_parameter_audit(self):
  self.assertEqual(len(ah.audit_parameters(30)),27)
if __name__=="__main__":unittest.main()
