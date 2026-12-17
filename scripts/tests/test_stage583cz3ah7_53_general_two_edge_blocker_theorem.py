import importlib.util
import pathlib
import unittest

SCRIPT=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_53_general_two_edge_blocker_theorem.py"
SPEC=importlib.util.spec_from_file_location("ah753",SCRIPT)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH753Tests(unittest.TestCase):
    def test_original_case_reproduces_18(self):
        L={"P01","P10","P13","P17"}
        R={"P04","P05","P11","P18"}
        C={"P20","P24"}
        cert=ah.derive_certificate(L,R,C)
        self.assertEqual(cert["minimal_transversals"]["count"],18)
        self.assertEqual(len(cert["minimal_transversals"]["cross_pairs"]),16)
        self.assertTrue(cert["verification"]["analytic_equals_exhaustive"])
    def test_general_cardinality_formula(self):
        for m,n,k in [(1,1,1),(1,3,2),(2,2,3),(3,4,1)]:
            L={f"L{i}" for i in range(m)}
            R={f"R{i}" for i in range(n)}
            C={f"C{i}" for i in range(k)}
            cert=ah.derive_certificate(L,R,C)
            self.assertEqual(cert["minimal_transversals"]["count"],k+m*n)
    def test_singletons_are_exactly_common_core(self):
        cert=ah.derive_certificate({"a","b"},{"x","y"},{"c","d"})
        self.assertEqual(cert["minimal_transversals"]["singletons"],[["c"],["d"]])
    def test_no_private_singleton_is_transversal(self):
        self.assertEqual(ah.brute_minimal_transversals(({"a","b","c"},{"x","y","c"}),{"a","b","x","y","c"}),
          frozenset({frozenset({"c"}),frozenset({"a","x"}),frozenset({"a","y"}),frozenset({"b","x"}),frozenset({"b","y"})}))
    def test_disjointness_is_required(self):
        with self.assertRaises(ValueError): ah.validate_partition({"a","x"},{"x","b"},{"c"})
    def test_all_three_parts_must_be_nonempty(self):
        with self.assertRaises(ValueError): ah.validate_partition(set(),{"b"},{"c"})
        with self.assertRaises(ValueError): ah.validate_partition({"a"},{"b"},set())
    def test_three_part_structure_has_exact_graph_degrees(self):
        cert=ah.derive_certificate({"l1","l2"},{"r1","r2","r3"},{"c"})
        self.assertEqual(set(cert["incidence_graph"]["left_degrees"].values()),{3})
        self.assertEqual(set(cert["incidence_graph"]["right_degrees"].values()),{2})

if __name__=="__main__": unittest.main()
