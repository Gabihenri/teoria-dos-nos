import importlib.util, pathlib, unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_7_holonomy_strata.py"
SPEC=importlib.util.spec_from_file_location("ah77",MODULE)
ah77=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah77)

class HolonomyStrataTests(unittest.TestCase):
    def fixture(self):
        # h=1 occurs in two components; h=2 occurs in only one.
        # The W-C association is intentionally asymmetric by H.
        components=[
            {"component_root":1,"C8_total":3,"cells":[[0,"8"],[3,"4"]]},
            {"component_root":2,"C8_total":2,"cells":[[0,"4"],[2,"4"]]},
        ]
        global_m=[[0,0] for _ in range(30)]
        for c in components:
            for idx,v in c["cells"]: global_m[idx//2][idx%2]+=int(v)
        return {"components_with_paths":2,"joint_by_component_decompositions":components,
                "joint_global_30x2_decompositions":global_m}

    def test_weighted_holonomy_decomposition_and_absent_stratum(self):
        r=ah77.analyze(self.fixture())["groups"]["global"]
        hs=r["holonomy_strata"]
        self.assertEqual(hs[0]["raw_decompositions"],12)
        self.assertEqual(hs[1]["raw_decompositions"],8)
        self.assertEqual(hs[0]["component_count_with_positive_mass"],2)
        self.assertEqual(hs[1]["component_count_with_positive_mass"],2)
        self.assertAlmostEqual(r["I_W_C_given_H_bits"],
            sum(x["weighted_MI_contribution_bits"] for x in hs),places=12)

    def test_one_holonomy_absent(self):
        items=[(1,[[8,0]]+[[0,0] for _ in range(29)])]
        r=ah77.stratify(items)
        self.assertEqual(r["holonomy_strata"][1]["raw_decompositions"],0)
        self.assertIsNone(r["holonomy_strata"][1]["I_W_C_given_h_bits"])
        self.assertEqual(r["holonomy_strata"][1]["weighted_MI_contribution_bits"],0)

    def test_rejects_bad_global_reconciliation(self):
        d=self.fixture(); d["joint_global_30x2_decompositions"][0][0]+=1
        with self.assertRaises(ValueError): ah77.analyze(d)

if __name__=="__main__": unittest.main()
