import importlib.util
import json
import pathlib
import tempfile
import unittest

SCRIPT=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_52_direct_transversal_proof.py"
SPEC=importlib.util.spec_from_file_location("ah752",SCRIPT)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH752Tests(unittest.TestCase):
    def synthetic_data(self):
        return {"active_classes":list(ah.ACTIVE),"source_sha256":ah.SOURCE_SHA,
          "thresholds":{"{2,3}":{"0.1":[sorted(ah.LEFT|ah.COMMON),sorted(ah.RIGHT|ah.COMMON)]}}}
    def test_two_edge_structure_derives_18_minimal_transversals(self):
        result=ah.derive(self.synthetic_data())
        theorem=result["theorem"]
        self.assertEqual(theorem["total_minimal_transversal_count"],18)
        self.assertEqual(theorem["cross_pair_count"],16)
        self.assertTrue(result["independent_check"]["analytic_equals_exhaustive"])
    def test_common_vertices_are_exact_singleton_transversals(self):
        result=ah.derive(self.synthetic_data())
        self.assertEqual(result["theorem"]["singleton_minimal_transversals"],[["P20"],["P24"]])
    def test_every_cross_pair_is_minimal(self):
        edges=[ah.LEFT|ah.COMMON,ah.RIGHT|ah.COMMON]
        blockers=set(ah.minimal_transversals_bruteforce(edges,ah.ACTIVE))
        self.assertEqual(sum(frozenset((l,r)) in blockers for l in ah.LEFT for r in ah.RIGHT),16)
    def test_wrong_hypergraph_rejected(self):
        data=self.synthetic_data()
        data["thresholds"]["{2,3}"]["0.1"].append(["P01","P04","P20","P24"])
        with self.assertRaises(ValueError): ah.derive(data)
    def test_transversal_with_three_private_vertices_not_minimal(self):
        edges=[ah.LEFT|ah.COMMON,ah.RIGHT|ah.COMMON]
        blockers=set(ah.minimal_transversals_bruteforce(edges,ah.ACTIVE))
        self.assertNotIn(frozenset(("P01","P10","P04")),blockers)
    def test_missing_common_vertex_not_singleton_transversal(self):
        edges=[ah.LEFT|ah.COMMON,ah.RIGHT|ah.COMMON]
        blockers=set(ah.minimal_transversals_bruteforce(edges,ah.ACTIVE))
        self.assertIn(frozenset(("P20",)),blockers)
        self.assertIn(frozenset(("P24",)),blockers)
        self.assertNotIn(frozenset(("P09",)),blockers)

if __name__=="__main__": unittest.main()
