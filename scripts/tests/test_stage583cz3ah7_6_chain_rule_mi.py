import importlib.util, pathlib, unittest
MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_6_chain_rule_mi.py"
SPEC=importlib.util.spec_from_file_location("ah76",MODULE)
ah76=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah76)

class ChainRuleTests(unittest.TestCase):
    def data(self):
        # Two components, one W class per component, with differing holonomy
        # supports. Each component has local MI zero; pooled W-H MI is positive.
        c1={"component_root":1,"C8_total":2,"cells":[[0,"8"]]}
        c2={"component_root":2,"C8_total":2,"cells":[[3,"8"]]}
        # A third component has two D8 rows deterministically paired to H.
        c3={"component_root":3,"C8_total":2,"cells":[[0,"4"],[3,"4"]]}
        gm=[[0,0] for _ in range(30)]
        for c in (c1,c2,c3):
            for idx,v in c["cells"]: gm[idx//2][idx%2]+=int(v)
        return {"components_with_paths":3,"joint_by_component_decompositions":[c1,c2,c3],
                "joint_global_30x2_decompositions":gm}

    def test_chain_rule_and_between_component_effect(self):
        r=ah76.analyze(self.data())
        z=r["zero_local_MI_complement"]
        self.assertAlmostEqual(z["I_W_H_given_C_bits"],0,places=12)
        self.assertGreater(z["between_component_difference_bits"],0)
        self.assertAlmostEqual(z["I_W_H_bits"],z["between_component_difference_bits"],places=12)
        self.assertLess(abs(z["chain_rule_residual_bits"]),1e-12)

    def test_single_component_has_no_between_component_information(self):
        m=[[0,0] for _ in range(30)]; m[0]=[4,4]
        r=ah76.metrics([(7,m)])
        self.assertAlmostEqual(r["I_W_C_bits"],0,places=12)
        self.assertAlmostEqual(r["I_W_C_given_H_bits"],0,places=12)
        self.assertAlmostEqual(r["chain_rule_residual_bits"],0,places=12)

    def test_rejects_bad_reconciliation(self):
        d=self.data(); d["joint_global_30x2_decompositions"][0][0]+=1
        with self.assertRaises(ValueError): ah76.analyze(d)

if __name__=="__main__": unittest.main()
