#!/usr/bin/env python3
"""Regression tests for generic tangle connectivity validation."""
import copy
import unittest

from verify_tangle_connectivity import validate


def fixture():
    darts = ["a", "b", "c", "d"]
    dart_flows = {"a": "OUT", "b": "OUT", "c": "IN", "d": "IN"}
    ports = [{"id": f"P{i}", "orientation": "IN" if dart_flows[dart] == "OUT" else "OUT"}
             for i, dart in enumerate(darts)]
    arcs = [{
        "id": f"e{i}",
        "endpoints": [
            {"kind": "crossing", "crossing_id": "X", "dart_id": dart, "flow": dart_flows[dart]},
            {"kind": "boundary", "port_id": f"P{i}", "flow": "IN" if dart_flows[dart] == "OUT" else "OUT"},
        ],
    } for i, dart in enumerate(darts)]
    return {
        "crossings": [{
            "id": "X", "darts": darts,
            "strands": [["a", "c"], ["b", "d"]],
            "over_strand": ["a", "c"], "sign": 1,
        }],
        "boundary_ports": ports,
        "arcs": arcs,
    }


class TangleConnectivityTests(unittest.TestCase):
    def test_valid_oriented_tangle_passes(self):
        self.assertEqual(validate(fixture()), [])

    def test_missing_dart_endpoint_is_rejected(self):
        data = fixture()
        data["arcs"].pop()
        self.assertTrue(any("occurs 0 times" in e for e in validate(data)))

    def test_duplicate_dart_endpoint_is_rejected(self):
        data = fixture()
        data["arcs"][1]["endpoints"][0]["dart_id"] = "a"
        self.assertTrue(any("occurs 2 times" in e for e in validate(data)))

    def test_same_arc_endpoint_twice_is_rejected(self):
        data = fixture()
        data["arcs"][0]["endpoints"][1] = copy.deepcopy(data["arcs"][0]["endpoints"][0])
        self.assertTrue(any("cannot pair an endpoint with itself" in e for e in validate(data)))

    def test_arc_orientation_must_be_opposed(self):
        data = fixture()
        data["arcs"][0]["endpoints"][1]["flow"] = "OUT"
        self.assertTrue(any("one OUT endpoint" in e for e in validate(data)))

    def test_boundary_orientation_must_match_incident_arc(self):
        data = fixture()
        data["boundary_ports"][0]["orientation"] = "OUT"
        self.assertTrue(any("disagrees with port orientation" in e for e in validate(data)))

    def test_strand_pairs_must_partition_darts(self):
        data = fixture()
        data["crossings"][0]["strands"] = [["a", "b"], ["b", "d"]]
        self.assertTrue(any("partition the four darts" in e for e in validate(data)))

    def test_each_oriented_strand_has_one_in_and_one_out_dart(self):
        data = fixture()
        # Keep each arc and boundary port individually well-oriented, but make
        # both darts of the first crossing strand point out of the crossing.
        data["arcs"][2]["endpoints"][0]["flow"] = "OUT"
        data["boundary_ports"][2]["orientation"] = "IN"
        data["arcs"][2]["endpoints"][1]["flow"] = "IN"
        self.assertTrue(any("strand pair 1 must have one IN dart and one OUT dart" in e
                            for e in validate(data)))

    def test_boolean_sign_is_rejected(self):
        data = fixture()
        data["crossings"][0]["sign"] = True
        self.assertTrue(any("integer +1 or -1" in e for e in validate(data)))

    def test_malformed_arc_record_is_rejected_without_crashing(self):
        data = fixture()
        data["arcs"][0] = None
        self.assertTrue(any("every arc must be an object" in e for e in validate(data)))

    def test_unhashable_endpoint_identifier_is_rejected_without_crashing(self):
        data = fixture()
        data["arcs"][0]["endpoints"][1]["port_id"] = []
        self.assertTrue(any("string port_id" in e for e in validate(data)))

    def test_unhashable_flow_is_rejected_without_crashing(self):
        data = fixture()
        data["arcs"][0]["endpoints"][0]["flow"] = []
        self.assertTrue(any("flow must be IN or OUT" in e for e in validate(data)))

    def test_unhashable_crossing_id_is_rejected_without_crashing(self):
        data = fixture()
        data["crossings"][0]["id"] = []
        self.assertTrue(any("crossing needs a non-empty string ID" in e
                            for e in validate(data)))

    def test_unhashable_boundary_port_id_is_rejected_without_crashing(self):
        data = fixture()
        data["boundary_ports"][0]["id"] = []
        self.assertTrue(any("boundary port needs a non-empty string ID" in e
                            for e in validate(data)))

    def test_crossing_and_dart_ids_cannot_alias_via_separator(self):
        data = fixture()
        data["crossings"][0]["darts"] = ["a:b", "c", "d", "e"]
        data["crossings"][0]["strands"] = [["a:b", "d"], ["c", "e"]]
        data["crossings"][0]["over_strand"] = ["a:b", "d"]
        data["arcs"] = [{
            "id": f"left-{i}",
            "endpoints": [
                {"kind": "crossing", "crossing_id": "X", "dart_id": dart, "flow": "OUT"},
                {"kind": "boundary", "port_id": f"P{i}", "flow": "IN"},
            ],
        } for i, dart in enumerate(["c", "d", "e"], start=1)]
        data["crossings"].append({
            "id": "X:a", "darts": ["b", "f", "g", "h"],
            "strands": [["b", "g"], ["f", "h"]],
            "over_strand": ["b", "g"], "sign": 1,
        })
        data["boundary_ports"] = [
            {"id": f"P{i}", "orientation": "IN"} for i in range(1, 8)
        ]
        data["arcs"].extend({
            "id": f"right-{i}",
            "endpoints": [
                {"kind": "crossing", "crossing_id": "X:a", "dart_id": dart, "flow": "OUT"},
                {"kind": "boundary", "port_id": f"P{i+3}", "flow": "IN"},
            ],
        } for i, dart in enumerate(["b", "f", "g", "h"], start=1))
        # X/a:b is deliberately omitted; X:a/b is present.
        self.assertTrue(any("('crossing', 'X', 'a:b') occurs 0 times" in e
                            for e in validate(data)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
