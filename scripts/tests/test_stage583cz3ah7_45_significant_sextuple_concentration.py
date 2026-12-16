import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_45_significant_sextuple_concentration.py"
s=importlib.util.spec_from_file_location("ah745",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH745Tests(unittest.TestCase):
 def test_active_partition_cardinalities(self):
  self.assertEqual(len(m.ACTIVE_CLASSES),13);self.assertEqual(len(m.ZERO_CLASSES),9)
  self.assertEqual(len(list(m.itertools.combinations(m.ACTIVE_CLASSES,6))),1716)
 def test_significant_set_summary(self):
  q1=list(m.ACTIVE_CLASSES[:6]);q2=list(m.ACTIVE_CLASSES[1:7])
  z=m.summarize_sets([q1,q2])
  self.assertEqual(z["count"],2);self.assertTrue(z["all_sextuples_inside_active_universe"])
  self.assertEqual(z["class_frequency"][0]["count"],2)
 def test_cross_holonomy_jaccard(self):
  a={"sextuples":[["P01","P04","P05","P09","P10","P11"],["P01","P04","P05","P09","P10","P13"]]}
  b={"sextuples":[["P01","P04","P05","P09","P10","P11"]]}
  z=m.compare(a,b)
  self.assertEqual(z["intersection_count"],1);self.assertEqual(z["only_{1,4}_count"],1)
  self.assertEqual(z["jaccard"],0.5)
 def test_reject_duplicate_significant_sextuples(self):
  q=list(m.ACTIVE_CLASSES[:6])
  with self.assertRaises(ValueError):m.summarize_sets([q,q])
 def test_manifest_cardinality_checks(self):
  manifest={"active_classes":list(m.ACTIVE_CLASSES),"thresholds":{"{1,4}":{"0.01":[list(m.ACTIVE_CLASSES[:6])],"0.1":[]},"{2,3}":{"0.01":[],"0.1":[]}}}
  with self.assertRaises(ValueError):m.analyze(manifest)
if __name__=="__main__":unittest.main()
