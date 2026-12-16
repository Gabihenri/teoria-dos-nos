import importlib.util, pathlib, unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_14_structural_recurrence_association.py"
SPEC=importlib.util.spec_from_file_location("ah714",MODULE)
ah714=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah714)

class StructuralAssociationTests(unittest.TestCase):
    def test_histogram_entropy(self):
        self.assertAlmostEqual(ah714.entropy_counts([1,1,1,1]),2.0)
        self.assertEqual(ah714.entropy_counts([4,0,0]),0.0)

    def test_average_rank_spearman_with_ties(self):
        self.assertAlmostEqual(ah714.spearman([1,1,2,2],[2,2,4,4]),1.0)
        self.assertAlmostEqual(ah714.spearman([1,1,2,2],[4,4,2,2]),-1.0)
        self.assertIsNone(ah714.spearman([1,1,1],[3,4,5]))

    def test_quantiles(self):
        self.assertEqual(ah714.quantile([1,2,3,4],.5),2.5)
        self.assertEqual(ah714.quantile([1,2,3,4],.25),1.75)

    def test_structural_feature_identities(self):
        item={"root":7,"rows":2,"columns":2,"edges":3,
          "row_degree_histogram":[[1,1],[2,1]],
          "column_degree_histogram":[[1,1],[2,1]],
          "coefficient_histogram":[1,1,1,0]}
        f=ah714.structural_features(item,5)
        self.assertEqual(f["vertices"],4);self.assertEqual(f["cycle_rank_beta"],0)
        self.assertAlmostEqual(f["edge_vertex_ratio"],.75)

    def test_duplicate_root_and_missing_crosswalk_rejected(self):
        ah71={"status":"passed","components_with_paths":1,
          "joint_by_component_decompositions":[{"component_root":7,"C8_total":0}]}
        ab={"status":"passed","components":40709,"components_data":[]}
        ah713={"status":"validated","groups":{}}
        with self.assertRaises(ValueError): ah714.analyze(ah71,ab,ah713)

if __name__=="__main__":unittest.main()
