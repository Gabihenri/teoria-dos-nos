import importlib.util,pathlib,unittest,math
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_63_triple_obstruction.py"
S=importlib.util.spec_from_file_location("ah763",P);ah=importlib.util.module_from_spec(S);S.loader.exec_module(ah)
class AH763(unittest.TestCase):
 def test_triple_generator_count(self):
  self.assertEqual(ah.triple_generation_upper_bound(6,4,2),8)
  self.assertEqual(ah.triple_generation_upper_bound(6,6,0),15)
 def test_missing_levels_bound_for_all_parameters(self):
  for m in range(4,31):
   for q in range(m+1):
    for t in range(m-q+1):
     self.assertGreaterEqual(ah.missing_levels_lower_bound(m,q,t),math.comb(m,3))
 def test_improved_no_singleton_bounds(self):
  for m in range(6,31):
   self.assertEqual(ah.no_singleton_upper_bound(m),2**m-math.comb(m,3))
   self.assertLess(ah.no_singleton_upper_bound(m),2**m-math.comb(m,2))
 def test_universal_bound_values(self):
  self.assertEqual([ah.universal_upper_bound(m) for m in range(6,11)],
                   [48,96,200,428,904])
 def test_audit(self):
  rows=ah.audit_arithmetic(30)
  self.assertEqual(len(rows),27)
if __name__=="__main__":unittest.main()
