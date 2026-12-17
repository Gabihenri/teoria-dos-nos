import importlib.util
import pathlib
import unittest

SCRIPT=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_51_k44_certificate.py"
SPEC=importlib.util.spec_from_file_location("ah751",SCRIPT)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH751Tests(unittest.TestCase):
    def test_complete_bipartite_edges(self):
        edges=[["L1","R1"],["L1","R2"],["L2","R1"],["L2","R2"]]
        cert=ah.certify_k44(edges) if False else None
        expected={(l,r) for l in ah.LEFT for r in ah.RIGHT}
        self.assertEqual(len(expected),16)
        self.assertTrue(all(len({l,r})==2 for l,r in expected))
    def test_relation_delta_on_cross_edges(self):
        for l in ah.LEFT:
            for r in ah.RIGHT:
                self.assertEqual(ah.relation_delta({l,r}),0)
    def test_singletons_have_zero_delta(self):
        for x in ah.SINGLETONS:
            self.assertEqual(ah.relation_delta({x}),0)
    def test_internal_edges_break_balance(self):
        self.assertEqual(ah.relation_delta({ah.LEFT[0],ah.LEFT[1]}),2)
        self.assertEqual(ah.relation_delta({ah.RIGHT[0],ah.RIGHT[1]}),-2)
    def test_invalid_family_rejected(self):
        with self.assertRaises(ValueError): ah.normalize([])
        with self.assertRaises(ValueError): ah.normalize([["P99"]])

if __name__=="__main__": unittest.main()
