import importlib.util,pathlib,unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_15_profile_cohort_recurrence.py"
SPEC=importlib.util.spec_from_file_location("ah715",MODULE)
ah715=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah715)

class ProfileCohortTests(unittest.TestCase):
    def test_signature_hash_deterministic_and_sensitive(self):
        a={"rows":2,"columns":2,"edges":3,"row_degree_histogram":[[1,1],[2,1]],
           "column_degree_histogram":[[1,1],[2,1]],"coefficient_histogram":[1,1,1,0]}
        b=dict(a)
        self.assertEqual(ah715.canonical_signature(a)[1],ah715.canonical_signature(b)[1])
        b["edges"]=4
        self.assertNotEqual(ah715.canonical_signature(a)[1],ah715.canonical_signature(b)[1])

    def test_profile_aggregation_and_enrichment(self):
        profile={"profile_id":"P01","signature_sha256":"abc","signature":{"rows":2},
                 "multiplicity_583AB":4}
        roots=[10,11,12,13];c8={10:10,11:0,12:20,13:0}
        counts={10:{"classes_top1":2,"classes_top5":2,"classes_top10":3},
                11:{"classes_top1":0,"classes_top5":1,"classes_top10":1}}
        r=ah715.aggregate_profile(profile,roots,c8,counts,5,8,8)
        self.assertEqual(r["components_with_paths_AH71"],4)
        self.assertEqual(r["components_C8_positive"],2)
        self.assertEqual(r["top10_appearances"],4)
        self.assertEqual(r["components_ever_top10"],2)
        self.assertAlmostEqual(r["top10_enrichment_vs_component_share"],1.0)

    def test_median_even_and_odd(self):
        self.assertEqual(ah715.median([1,3,2]),2)
        self.assertEqual(ah715.median([1,2,3,4]),2.5)

    def test_recurrence_counts_from_class_lists(self):
        data={"groups":{"global":{"positive":{"H_1_4_excess":{
          "eligible_class_count":2,"root_recurrence":[
            {"component_root":7,"classes_top1":2,"classes_top5":2,"classes_top10":2},
            {"component_root":8,"classes_top1":0,"classes_top5":1,"classes_top10":1},
            {"component_root":9,"classes_top1":0,"classes_top5":1,"classes_top10":1}],
          "eligible_classes":[{"top10_roots":[7,8]},{"top10_roots":[7,9]}]}}}}}
        n,c=ah715.recurrence_counts(data,"global","positive","H_1_4_excess")
        self.assertEqual(n,2);self.assertEqual(c[7]["classes_top10"],2);self.assertEqual(c[7]["classes_top5"],2)

if __name__=="__main__":unittest.main()
