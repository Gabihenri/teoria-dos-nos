import importlib.util, pathlib, unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_13_interclass_dominant_recurrence.py"
SPEC=importlib.util.spec_from_file_location("ah713",MODULE)
ah713=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah713)

def direction(roots):
    return {"defined":True,"directional_discrepancy":{"H_1_4_excess":{
      "support_count":len(roots),"top_components":[{"component_root":r,"discrepancy_mass":float(len(roots)-i)} for i,r in enumerate(roots)],
      "top_k_shares":{"1":1.0,"5":1.0,"10":1.0}}}}

def cls(i,word,roots):
    return {"class_index":i,"canonical_word":word,"signs":{"positive":direction(roots),"negative_absolute":{"defined":False}}}

class RecurrenceTests(unittest.TestCase):
    def test_recurrent_root_counts(self):
        r=ah713.analyze_slice("global","positive","H_1_4_excess",[
          cls(0,"00000000",[10,20,30]),cls(1,"00000001",[10,40,50]),cls(2,"00000011",[10,60,70])])
        root=next(x for x in r["root_recurrence"] if x["component_root"]==10)
        self.assertEqual(root["classes_top1"],3)
        self.assertEqual(root["classes_top10"],3)
        self.assertEqual(r["eligible_class_count"],3)

    def test_identical_disjoint_partial_jaccard(self):
        self.assertEqual(ah713.jaccard([1,2],[1,2]),1)
        self.assertEqual(ah713.jaccard([1,2],[3,4]),0)
        self.assertAlmostEqual(ah713.jaccard([1,2,3],[2,3,4]),.5)

    def test_empty_and_undefined_excluded(self):
        empty={"class_index":0,"canonical_word":"00000000","signs":{"positive":{"defined":True,
          "directional_discrepancy":{"H_1_4_excess":{"support_count":0,"top_components":[]}}}}}
        undefined={"class_index":1,"canonical_word":"00000001","signs":{"positive":{"defined":False}}}
        r=ah713.analyze_slice("global","positive","H_1_4_excess",[empty,undefined])
        self.assertEqual(r["eligible_class_count"],0)
        self.assertEqual(r["pairwise_top10_jaccard"]["pair_count"],0)

    def test_frequency_bound(self):
        r=ah713.analyze_slice("global","positive","H_1_4_excess",[
          cls(0,"00000000",[10,20]),cls(1,"00000001",[10,30])])
        for row in r["root_recurrence"]:
            self.assertLessEqual(row["classes_top10"],r["eligible_class_count"])
            self.assertGreaterEqual(row["frequency_top10"],0)
            self.assertLessEqual(row["frequency_top10"],1)

    def test_top10_tie_break_order_preserved(self):
        r=ah713.analyze_slice("global","positive","H_1_4_excess",[cls(0,"00000000",[9,2,7])])
        self.assertEqual(r["eligible_classes"][0]["top10_roots"],[9,2,7])

if __name__=="__main__": unittest.main()
