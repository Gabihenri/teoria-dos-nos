import importlib.util, pathlib, unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_11_support_weight_decomposition.py"
SPEC=importlib.util.spec_from_file_location("ah711",MODULE)
ah711=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah711)

class SupportWeightTests(unittest.TestCase):
    def test_identical_profiles(self):
        r=ah711.profile_decomposition([2,3,0],[4,6,0])
        self.assertEqual(r["support"]["jaccard"],1)
        self.assertAlmostEqual(r["global_metrics"]["total_variation_distance"],0)
        self.assertAlmostEqual(r["tv_decomposition"]["exclusive_support_component"],0)
        self.assertAlmostEqual(r["tv_decomposition"]["shared_support_redistribution_component"],0)
        self.assertAlmostEqual(r["shared_support_conditional"]["metrics"]["weighted_overlap"],1)

    def test_disjoint_profiles(self):
        r=ah711.profile_decomposition([1,0],[0,1])
        self.assertEqual(r["support"]["jaccard"],0)
        self.assertAlmostEqual(r["tv_decomposition"]["exclusive_support_component"],1)
        self.assertAlmostEqual(r["tv_decomposition"]["shared_support_redistribution_component"],0)
        self.assertIsNone(r["shared_support_conditional"]["metrics"])

    def test_partial_support_and_conditional_weights(self):
        r=ah711.profile_decomposition([3,1,0,0],[0,1,2,0])
        self.assertEqual(r["support"]["intersection"],1)
        self.assertAlmostEqual(r["intersection_mass_fraction"][ah711.LABELS[0]],0.25)
        self.assertAlmostEqual(r["intersection_mass_fraction"][ah711.LABELS[1]],1/3)
        self.assertAlmostEqual(r["tv_decomposition"]["total_variation"],1-r["global_metrics"]["weighted_overlap"])
        self.assertAlmostEqual(r["tv_decomposition"]["reconciliation_residual"],0)

    def test_strict_subset_and_zero_vector(self):
        r=ah711.profile_decomposition([1,2,3],[0,4,6])
        self.assertEqual(r["support"]["coverage_of_a_by_b"],2/3)
        z=ah711.profile_decomposition([0,0],[1,0])
        self.assertFalse(z["defined"])
        self.assertIsNone(z["global_metrics"]["weighted_overlap"])
        self.assertIsNone(z["shared_support_conditional"])

    def test_conditional_same_and_different_weights(self):
        same=ah711.profile_decomposition([1,3,0],[0,2,6])
        self.assertAlmostEqual(same["shared_support_conditional"]["metrics"]["total_variation_distance"],0)
        diff=ah711.profile_decomposition([1,3,0],[0,6,2])
        self.assertGreater(diff["shared_support_conditional"]["metrics"]["total_variation_distance"],0)

    def test_symmetry_and_directional_coverage(self):
        a=[5,3,0,0]; b=[0,1,4,0]
        x=ah711.profile_decomposition(a,b); y=ah711.profile_decomposition(b,a)
        self.assertAlmostEqual(x["global_metrics"]["total_variation_distance"],y["global_metrics"]["total_variation_distance"])
        self.assertAlmostEqual(x["global_metrics"]["weighted_overlap"],y["global_metrics"]["weighted_overlap"])
        self.assertAlmostEqual(x["support"]["coverage_of_a_by_b"],y["support"]["coverage_of_b_by_a"])
        self.assertAlmostEqual(x["support"]["coverage_of_b_by_a"],y["support"]["coverage_of_a_by_b"])

    def test_rank_ties(self):
        self.assertAlmostEqual(ah711.spearman([1,1,3],[2,2,5]),1)

if __name__=="__main__": unittest.main()
