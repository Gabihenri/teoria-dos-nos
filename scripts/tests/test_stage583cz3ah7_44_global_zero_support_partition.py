import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_44_global_zero_support_partition.py"
s=importlib.util.spec_from_file_location("ah744",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH744Tests(unittest.TestCase):
 def test_binomial_partition(self):
  universe={f"P{i:02d}" for i in range(22)}
  zero=set(list(universe)[:9])
  all_q,forced,active=m.partition_sextuples(universe,zero)
  self.assertEqual(len(all_q),74613);self.assertEqual(len(forced),72897);self.assertEqual(len(active),1716)
 def test_every_active_set_avoids_zero_classes(self):
  universe=set("abcdefghij")
  zero={"a","b","c"}
  _,forced,active=m.partition_sextuples(universe,zero)
  self.assertTrue(all(not zero.intersection(q) for q in active))
  self.assertTrue(all(zero.intersection(q) for q in forced))
 def test_forced_plus_active_reconstructs_universe(self):
  universe=set("abcdefghijklmnopqrstuv")
  zero=set("abcdefghi")
  all_q,forced,active=m.partition_sextuples(universe,zero)
  self.assertEqual(len(forced)+len(active),len(all_q))
if __name__=="__main__":unittest.main()
