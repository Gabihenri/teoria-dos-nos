import importlib.util, pathlib, unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_9_kl_component_concentration.py"
SPEC=importlib.util.spec_from_file_location("ah79",MODULE)
ah79=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah79)

class ComponentConcentrationTests(unittest.TestCase):
    def test_signed_terms_and_positive_only_concentration(self):
        items=[(10,[[50,0]]+[[0,0] for _ in range(29)]),(20,[[50,0]]+[[0,0] for _ in range(29)])]
        # Add a second D8 class with a different component profile, in the same holonomy stratum.
        items[0][1][1][0]=40; items[1][1][1][0]=10
        result=ah79.analyze_group(items)["holonomy_strata"][0]["classes"]
        row=next(x for x in result if x["class_index"]==0)
        self.assertGreater(row["positive_cell_contribution_sum_bits"],0)
        self.assertLess(row["negative_cell_contribution_sum_bits"],0)
        self.assertGreater(row["effective_positive_components_2_power_H"],0)
        self.assertAlmostEqual(row["KL_contribution_bits"],
          row["positive_cell_contribution_sum_bits"]+row["negative_cell_contribution_sum_bits"],places=12)

    def test_zero_contribution_components_counted(self):
        items=[(1,[[4,0]]+[[0,0] for _ in range(29)]),(2,[[4,0]]+[[0,0] for _ in range(29)])]
        row=ah79.analyze_group(items)["holonomy_strata"][0]["classes"][0]
        self.assertEqual(row["components_with_zero_contribution"],2)
        self.assertIsNone(row["effective_positive_components_2_power_H"])

    def test_absent_holonomy(self):
        items=[(1,[[4,0]]+[[0,0] for _ in range(29)])]
        h=ah79.analyze_group(items)["holonomy_strata"][1]
        self.assertEqual(h["raw_decompositions"],0)
        self.assertIsNone(h["I_W_C_given_h_bits"])

    def test_global_reconciliation(self):
        components=[{"component_root":1,"C8_total":3,"cells":[[0,"8"],[3,"4"]]},
                    {"component_root":2,"C8_total":2,"cells":[[0,"4"],[2,"4"]]}]
        gm=[[0,0] for _ in range(30)]
        for item in components:
            for idx,n in item["cells"]: gm[idx//2][idx%2]+=int(n)
        data={"components_with_paths":2,"joint_by_component_decompositions":components,
              "joint_global_30x2_decompositions":gm}
        out=ah79.analyze(data)
        self.assertEqual(out["status"],"validated")
        self.assertEqual(out["partition"]["positive_local_MI_components"]+out["partition"]["zero_local_MI_components"],2)

if __name__=="__main__": unittest.main()
