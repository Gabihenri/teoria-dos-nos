import importlib.util, pathlib, unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_10_holonomy_alignment.py"
SPEC=importlib.util.spec_from_file_location("ah710",MODULE)
ah710=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah710)

class AlignmentTests(unittest.TestCase):
    def test_profile_metrics_identical_disjoint_and_partial(self):
        same=ah710.profile_metrics([1,2,0],[1,2,0])
        self.assertEqual(same["support_jaccard"],1.0)
        self.assertAlmostEqual(same["weighted_overlap"],1.0)
        self.assertAlmostEqual(same["bhattacharyya_coefficient"],1.0)
        self.assertAlmostEqual(same["cosine_similarity"],1.0)
        disjoint=ah710.profile_metrics([1,0],[0,1])
        self.assertEqual(disjoint["support_jaccard"],0.0)
        self.assertEqual(disjoint["weighted_overlap"],0.0)
        self.assertEqual(disjoint["bhattacharyya_coefficient"],0.0)
        self.assertEqual(disjoint["cosine_similarity"],0.0)
        partial=ah710.profile_metrics([2,1,0],[0,1,2])
        self.assertGreater(partial["support_jaccard"],0)
        self.assertLess(partial["support_jaccard"],1)

    def test_zero_profiles_and_constant_ranks(self):
        z=ah710.profile_metrics([0,0],[1,0])
        self.assertIsNone(z["weighted_overlap"])
        self.assertIsNone(z["bhattacharyya_coefficient"])
        self.assertIsNone(z["cosine_similarity"])
        self.assertIsNone(z["spearman_rank_correlation"])
        self.assertIsNone(ah710.spearman([1,1,1],[2,3,4]))

    def test_spearman_average_ties_and_symmetry(self):
        self.assertAlmostEqual(ah710.spearman([1,1,3],[2,2,5]),1.0)
        a=[1,0,2,0]; b=[0,2,1,0]
        x=ah710.profile_metrics(a,b); y=ah710.profile_metrics(b,a)
        for key in ("support_jaccard","weighted_overlap","bhattacharyya_coefficient","cosine_similarity","spearman_rank_correlation"):
            self.assertAlmostEqual(x[key],y[key])

    def test_signed_terms_and_same_class_two_holonomies(self):
        items=[(1,[[8,4],[2,6]]+[[0,0] for _ in range(28)]),
               (2,[[4,8],[6,2]]+[[0,0] for _ in range(28)])]
        result=ah710.group_analysis(items)
        self.assertEqual(result["classes"][0]["canonical_word"],"00000000")
        self.assertEqual(result["classes"][0]["positive_profile_alignment"]["support_intersection"],0)
        self.assertAlmostEqual(result["classes"][0]["positive_profile_alignment"]["weighted_overlap"],0.0)
        self.assertLess(abs(sum(result["classes"][0][k]["net_KL_contribution_bits"] for k in ("holonomy_1_4","holonomy_2_3"))),1.0)

    def test_absent_holonomy(self):
        items=[(1,[[8,0],[2,0]]+[[0,0] for _ in range(28)]),
               (2,[[4,0],[6,0]]+[[0,0] for _ in range(28)])]
        result=ah710.group_analysis(items)
        self.assertIsNone(result["I_W_C_given_h_bits"]["{2,3}"])
        self.assertIsNone(result["classes"][0]["positive_profile_alignment"]["weighted_overlap"])

    def test_census_global_reconciliation(self):
        components=[{"component_root":1,"C8_total":3,"cells":[[0,"8"],[3,"4"]]},
                    {"component_root":2,"C8_total":2,"cells":[[0,"4"],[2,"4"]]}]
        gm=[[0,0] for _ in range(30)]
        for item in components:
            for idx,n in item["cells"]: gm[idx//2][idx%2]+=int(n)
        out=ah710.analyze({"components_with_paths":2,"joint_by_component_decompositions":components,
          "joint_global_30x2_decompositions":gm})
        self.assertEqual(out["status"],"validated")

if __name__=="__main__": unittest.main()
