import importlib.util
import pathlib
import unittest

SCRIPT=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_51_k44_certificate.py"
SPEC=importlib.util.spec_from_file_location("ah751",SCRIPT)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH751Tests(unittest.TestCase):
    def test_exact_complete_bipartite_certificate(self):
        blockers=[{l,r} for l in ah.LEFT for r in ah.RIGHT]
        blockers += [{x} for x in ah.SINGLETONS]
        cert=ah.certify_blocker_graph(blockers)
        self.assertTrue(cert["is_exact_K44_plus_singletons"])
        self.assertEqual(cert["observed_cross_edges"],16)
        self.assertEqual(cert["missing_cross_edges"],[])
        self.assertEqual(cert["unexpected_two_element_edges"],[])
        self.assertTrue(cert["relation_holds_for_every_blocker"])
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
    def test_missing_cross_edge_fails_certificate(self):
        blockers=[{l,r} for l in ah.LEFT for r in ah.RIGHT]
        blockers.remove({ah.LEFT[0],ah.RIGHT[0]})
        blockers += [{x} for x in ah.SINGLETONS]
        cert=ah.certify_blocker_graph(blockers)
        self.assertFalse(cert["is_exact_K44_plus_singletons"])
        self.assertEqual(len(cert["missing_cross_edges"]),1)
    def test_invalid_family_rejected(self):
        with self.assertRaises(ValueError): ah.normalize([])
        with self.assertRaises(ValueError): ah.normalize([["P99"]])

if __name__=="__main__": unittest.main()
