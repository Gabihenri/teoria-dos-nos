import importlib.util
import pathlib
import unittest

MODULE=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_5_zero_mi_support_signatures.py"
SPEC=importlib.util.spec_from_file_location("ah75",MODULE)
ah75=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah75)

class ZeroMISupportTests(unittest.TestCase):
    def fixture(self):
        words=ah75.classes_d8()
        # Single D8 row with both holonomies: MI(W;H)=0.
        c1={"component_root":1,"C8_total":2,"cells":[[0,"4"],[1,"4"]]}
        # Single D8 row and one holonomy: MI(W;H)=0.
        c2={"component_root":2,"C8_total":1,"cells":[[34,"4"]]}
        # Empty component.
        c3={"component_root":3,"C8_total":0,"cells":[]}
        # Positive local MI: two words deterministically paired with two holonomies.
        c4={"component_root":4,"C8_total":2,"cells":[[0,"4"],[3,"4"]]}
        gm=[[0,0] for _ in range(30)]
        for item in (c1,c2,c4):
            for idx,raw in item["cells"]: gm[idx//2][idx%2]+=int(raw)
        hist=[{"canonical_word":words[0],"cycles":"3"},
              {"canonical_word":words[1],"cycles":"1"},
              {"canonical_word":words[17],"cycles":"1"}]
        return {"components_with_paths":4,"joint_by_component_decompositions":[c1,c2,c3,c4],
                "joint_global_30x2_decompositions":gm,"provenance_word_dihedral_histogram":hist}

    def test_support_signatures_are_exact(self):
        r=ah75.analyze(self.fixture())
        self.assertEqual(r["status"],"validated")
        self.assertEqual(r["C8_zero_components"],1)
        self.assertEqual(r["C8_positive_zero_local_MI_components"],2)
        self.assertEqual(r["positive_local_MI_components"],1)
        self.assertEqual(r["support_pattern_count"],2)\n        self.assertEqual(r["exact_matrix_signature_count"],2)

    def test_rejects_global_mismatch(self):
        d=self.fixture(); d["joint_global_30x2_decompositions"][0][0]+=1
        with self.assertRaises(ValueError): ah75.analyze(d)

if __name__=="__main__": unittest.main()
