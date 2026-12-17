import importlib.util
import pathlib
import unittest

SCRIPT=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_55_bipartite_minimal_covers.py"
SPEC=importlib.util.spec_from_file_location("ah755",SCRIPT)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH755Tests(unittest.TestCase):
    def test_complete_k44_has_two_covers(self):
        L=[f"l{i}" for i in range(4)]; R=[f"r{i}" for i in range(4)]
        result=ah.audit_graph(L,R,[(l,r) for l in L for r in R],["c"])
        self.assertTrue(result["complete_bipartite"])
        self.assertEqual(result["minimal_vertex_cover_count"],2)
        self.assertEqual(result["second_blocker_hyperedge_count"],2)
    def test_incomplete_connected_path_has_three_covers(self):
        result=ah.audit_graph(["a","c"],["b","d"],[("a","b"),("c","b"),("c","d")],["z"])
        self.assertFalse(result["complete_bipartite"])
        self.assertEqual(result["minimal_vertex_cover_count"],3)
        self.assertEqual(result["second_blocker_hyperedge_count"],3)
    def test_smallest_complete_graph(self):
        result=ah.audit_graph(["l"],["r"],[("l","r")],["c"])
        self.assertEqual(result["minimal_vertex_covers"],[["l"],["r"]])
    def test_nonedge_has_mixed_maximal_independent_set(self):
        result=ah.audit_graph(["a","b"],["x","y"],[("a","x"),("a","y"),("b","x")],["c"])
        self.assertEqual(result["minimal_vertex_cover_count"],3)
        self.assertTrue(result["proof_certificate"]["mixed_maximal_independent_sets"])
    def test_rejects_disconnected_graph(self):
        with self.assertRaises(ValueError):
            ah.audit_graph(["a","b"],["x","y"],[("a","x"),("b","y")],["c"])
    def test_rejects_isolated_vertex(self):
        with self.assertRaises(ValueError):
            ah.audit_graph(["a","b"],["x"],[("a","x")],["c"])
    def test_rejects_empty_common_core(self):
        with self.assertRaises(ValueError):
            ah.audit_graph(["a"],["x"],[("a","x")],[])
    def test_exhaustive_small_graphs(self):
        result=ah.enumerate_small_graphs(3)
        self.assertEqual(result["connected_graphs_tested"],result["theorem_checks_passed"])
        self.assertGreater(result["connected_graphs_tested"],0)

if __name__=="__main__": unittest.main()
