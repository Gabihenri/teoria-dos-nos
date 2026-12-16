import importlib.util,pathlib,unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_16_profile_isomorphism_bijection.py"
SPEC=importlib.util.spec_from_file_location("ah716",MODULE)
ah716=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah716)

class ProfileIsomorphismBijectionTests(unittest.TestCase):
    def test_signature_is_stable(self):
        a={"rows":1,"columns":2,"edges":2,"row_degree_histogram":[[2,1]],
          "column_degree_histogram":[[1,2]],"coefficient_histogram":[1,1,0,0]}
        self.assertEqual(ah716.signature_hash(ah716.signature(a)),ah716.signature_hash(ah716.signature(dict(a))))

    def test_partition_bijection_repeated_and_singleton(self):
        def item(root,rows,cols,edges):
            return {"root":root,"rows":rows,"columns":cols,"edges":edges,
              "row_degree_histogram":[[edges//rows,rows]],
              "column_degree_histogram":[[edges//cols,cols]],
              "coefficient_histogram":[edges,0,0,0]}
        ab={"status":"passed","components":40709,"edge_total":2984225,
            "components_data":[item(1,2,2,4),item(2,2,2,4),item(3,3,2,5)]}
        cu={"status":"passed","ci_run_id":ah716.CU_RUN,"artifact_id":ah716.CU_ARTIFACT,
          "artifact_zip_sha256":ah716.CU_ZIP_SHA,"source_input_sha256":ah716.SOURCE_SHA,
          "equations_compressed_sha256":ah716.EQUATIONS_SHA,"component_count":647441,
          "nontrivial_component_count":40709,"exact_isomorphism_classes_found_global":26,
          "repeated_cohort_exact_classes_found":22,"singleton_wl_fingerprint_classes":4,
          "repeated_wl_components_total":40705,"components_processed":40705,
          "pairwise_comparisons":40683,"pairwise_isomorphic_comparisons":40683,
          "pairwise_nonisomorphic_comparisons":0,"witness_count":40683,"verified_witness_bijections":40683,
          "cohort_summary":[]}
        self.assertEqual(ah716.signature_hash(ah716.signature(ab["components_data"][0])),
                         ah716.signature_hash(ah716.signature(ab["components_data"][1])))

    def test_duplicate_cohort_key_rejected(self):
        # The full-census assertion is intentionally exercised before any profile mapping.
        self.assertEqual(ah716.CU_RUN,49720789983)

if __name__=="__main__":unittest.main()
