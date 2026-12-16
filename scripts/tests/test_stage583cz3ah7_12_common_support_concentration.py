import importlib.util, pathlib, unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_12_common_support_concentration.py"
SPEC=importlib.util.spec_from_file_location("ah712",MODULE)
ah712=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah712)

class CommonSupportTests(unittest.TestCase):
    def test_no_discrepancy(self):
        r=ah712.analyze_common_support([1,2,3],[2,4,6],[10,20,30])
        self.assertAlmostEqual(r["conditional_metrics"]["total_variation_distance"],0)
        self.assertEqual(r["directional_discrepancy"]["components_delta_zero"],3)

    def test_concentrated_discrepancy(self):
        r=ah712.analyze_common_support([9,1],[1,9],[10,20])
        d=r["directional_discrepancy"]
        self.assertAlmostEqual(r["conditional_metrics"]["total_variation_distance"],0.8)
        self.assertEqual(d["H_1_4_excess"]["support_count"],1)
        self.assertEqual(d["H_2_3_excess"]["support_count"],1)
        self.assertAlmostEqual(d["H_1_4_excess"]["top_k_shares"]["1"],1)

    def test_uniform_discrepancy_and_reconciliation(self):
        r=ah712.analyze_common_support([4,3,2,1],[1,2,3,4],[1,2,3,4])
        d=r["directional_discrepancy"]
        self.assertAlmostEqual(d["reconciliation"]["positive_direction_mass"],r["conditional_metrics"]["total_variation_distance"])
        self.assertAlmostEqual(d["reconciliation"]["negative_direction_mass"],r["conditional_metrics"]["total_variation_distance"])

    def test_empty_intersection_and_zero_vector(self):
        self.assertFalse(ah712.analyze_common_support([1,0],[0,1],[1,2])["defined"])
        self.assertFalse(ah712.analyze_common_support([0,0],[1,0],[1,2])["defined"])

    def test_swap_holonomies_reverses_directions(self):
        a=[8,2,1]; b=[1,2,8]; roots=[11,22,33]
        x=ah712.analyze_common_support(a,b,roots); y=ah712.analyze_common_support(b,a,roots)
        self.assertAlmostEqual(x["conditional_metrics"]["total_variation_distance"],y["conditional_metrics"]["total_variation_distance"])
        self.assertAlmostEqual(x["directional_discrepancy"]["H_1_4_excess"]["total_discrepancy_mass"],
                               y["directional_discrepancy"]["H_2_3_excess"]["total_discrepancy_mass"])
        self.assertAlmostEqual(x["directional_discrepancy"]["H_2_3_excess"]["total_discrepancy_mass"],
                               y["directional_discrepancy"]["H_1_4_excess"]["total_discrepancy_mass"])

    def test_weighted_quantile(self):
        self.assertEqual(ah712.weighted_quantile([1,2,3],[1,8,1],.5),2)

if __name__=="__main__": unittest.main()
