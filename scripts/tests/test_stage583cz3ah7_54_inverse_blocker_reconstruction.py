import importlib.util
import pathlib
import unittest

SCRIPT=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_54_inverse_blocker_reconstruction.py"
SPEC=importlib.util.spec_from_file_location("ah754",SCRIPT)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH754Tests(unittest.TestCase):
    def test_original_4_4_2_round_trip(self):
        result=ah.verify_forward_inverse({"l1","l2","l3","l4"},{"r1","r2","r3","r4"},{"c1","c2"})
        self.assertTrue(result["round_trip_exact"])
        self.assertEqual(result["forward_blocker_count"],18)
    def test_asymmetric_round_trip(self):
        result=ah.verify_forward_inverse({"l1"},{"r1","r2","r3"},{"c"})
        self.assertTrue(result["round_trip_exact"])
        self.assertEqual(len(result["recovered_original_hypergraph"]),2)
    def test_inverse_rejects_missing_cross_edge(self):
        B=set(ah.forward_blocker({"a","b"},{"x","y"},{"c"}))
        B.remove(frozenset(("a","x")))
        with self.assertRaises(ValueError): ah.inverse_reconstruct(B)
    def test_inverse_rejects_non_bipartite_pair_graph(self):
        B={frozenset(("c",)),frozenset(("a","x")),frozenset(("x","b")),frozenset(("b","a"))}
        with self.assertRaises(ValueError): ah.inverse_reconstruct(B)
    def test_inverse_rejects_disconnected_pair_graph(self):
        B={frozenset(("c",)),frozenset(("a","x")),frozenset(("b","y"))}
        with self.assertRaises(ValueError): ah.inverse_reconstruct(B)
    def test_inverse_rejects_higher_order_blocker(self):
        B={frozenset(("c",)),frozenset(("a","x","z"))}
        with self.assertRaises(ValueError): ah.inverse_reconstruct(B)
    def test_declared_universe_must_include_blocker_vertices(self):
        B=ah.forward_blocker({"a"},{"x"},{"c"})
        with self.assertRaises(ValueError): ah.inverse_reconstruct(B,{"a","c"})
    def test_double_blocker_matches_inverse_formula(self):
        B=ah.forward_blocker({"a","b"},{"x","y","z"},{"c","d"})
        recovered=ah.inverse_reconstruct(B)
        self.assertTrue(recovered["double_blocker_equals_reconstruction"])
        self.assertEqual(recovered["pair_graph"]["edges"],6)

if __name__=="__main__": unittest.main()
