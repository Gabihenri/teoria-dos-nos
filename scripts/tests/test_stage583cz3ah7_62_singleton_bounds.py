import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_62_singleton_bounds.py"
S=importlib.util.spec_from_file_location("ah762",P);ah=importlib.util.module_from_spec(S);S.loader.exec_module(ah)
class AH762(unittest.TestCase):
 def test_no_singleton_bound_example_cycle6(self):
  fam=[0b011,0b110,0b101]
  self.assertTrue(ah.incidence_connected(3,fam))
  self.assertEqual(ah.union_count(3,fam),5)
  self.assertLessEqual(ah.union_count(3,fam),ah.structural_upper_bounds(3)["no_singletons"])
 def test_singleton_collision_bound(self):
  fam=[0b0001,0b0011,0b0110,0b1100]
  self.assertTrue(ah.incidence_connected(4,fam))
  self.assertLessEqual(ah.union_count(4,fam),ah.structural_upper_bounds(4)["has_singleton"])
 def test_exact_stratified_census(self):
  r=ah.run(4)
  self.assertEqual([x["overall_maximum"] for x in r["exhaustive_census"]],[2,3,5,10])
  self.assertEqual(r["exhaustive_census"][3]["maximum_union_count_by_singleton_generators"],
                   {"0":10,"1":9,"2":9,"3":9})
  self.assertEqual(sum(map(int,r["exhaustive_census"][3]["connected_families_by_singleton_generators"].values())),36317)
 def test_general_bounds_are_strict(self):
  for m in range(2,15):
   self.assertLess(ah.structural_upper_bounds(m)["universal"],1<<m)
if __name__=="__main__":unittest.main()
