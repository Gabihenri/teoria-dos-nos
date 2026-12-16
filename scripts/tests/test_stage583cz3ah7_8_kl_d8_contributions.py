import importlib.util, pathlib, unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_8_kl_d8_contributions.py"
SPEC=importlib.util.spec_from_file_location("ah78",MODULE)
ah78=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah78)

class KLContributionTests(unittest.TestCase):
    def test_negative_row_contribution_and_nonnegative_total_mi(self):
        matrix=[[50,50],[90,10]]
        values=ah78.row_kl_contributions(matrix)
        cells=ah78.signed_cell_contributions(matrix)
        self.assertGreaterEqual(values[0],0)
        self.assertGreater(values[1],0)
        self.assertLess(cells[0][0],0)
        self.assertGreater(cells[0][1],0)
        self.assertGreaterEqual(ah78.mi_matrix(matrix),0)
        self.assertAlmostEqual(sum(values),ah78.mi_matrix(matrix),places=12)

    def test_absent_holonomy_has_no_division_by_zero(self):
        items=[(1,[[8,0]]+[[0,0] for _ in range(29)])]
        result=ah78.analyze_group(items)["holonomy_strata"][1]
        self.assertEqual(result["raw_decompositions"],0)
        self.assertIsNone(result["I_W_C_given_h_bits"])
        self.assertEqual(result["d8_contributions"],[])

    def test_component_and_global_reconciliation(self):
        components=[
          {"component_root":1,"C8_total":3,"cells":[[0,"8"],[3,"4"]]},
          {"component_root":2,"C8_total":2,"cells":[[0,"4"],[2,"4"]]}
        ]
        gm=[[0,0] for _ in range(30)]
        for c in components:
            for i,v in c["cells"]: gm[i//2][i%2]+=int(v)
        data={"components_with_paths":2,"joint_by_component_decompositions":components,
              "joint_global_30x2_decompositions":gm}
        result=ah78.analyze(data)
        self.assertEqual(result["status"],"validated")
        for group in result["groups"].values():
            for h in group["holonomy_strata"]:
                self.assertLess(abs(h["reconciliation_residual_bits"]),1e-12)

    def test_rejects_bad_global_matrix(self):
        components=[{"component_root":1,"C8_total":1,"cells":[[0,"4"]]}]
        gm=[[0,0] for _ in range(30)]; gm[0][0]=5
        with self.assertRaises(ValueError):
            ah78.analyze({"components_with_paths":1,"joint_by_component_decompositions":components,
                          "joint_global_30x2_decompositions":gm})

if __name__=="__main__": unittest.main()
