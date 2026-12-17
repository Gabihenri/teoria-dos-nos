import unittest
from scripts.verify_oriented_tangle_transcription import (
    Crossing, OrientedArc, OrientedTangle, validate_tangle,
)

def valid():
    return OrientedTangle(
        "synthetic",
        ("N", "E", "S", "W"),
        (Crossing("c1", ("a", "b", "c", "d"), ("a", "c"), 1),),
        (
            OrientedArc("arc1", ("port", "N"), ("crossing", "a")),
            OrientedArc("arc2", ("crossing", "b"), ("port", "E")),
            OrientedArc("arc3", ("crossing", "c"), ("port", "S")),
            OrientedArc("arc4", ("crossing", "d"), ("port", "W")),
        ),
    )

class TestOrientedTangleTranscription(unittest.TestCase):
    def test_accepts_consistent_synthetic_tangle(self):
        self.assertEqual(validate_tangle(valid()), [])

    def test_rejects_duplicate_boundary_ports(self):
        t = valid()
        bad = OrientedTangle(t.tangle_id, ("N", "E", "S", "N"), t.crossings, t.arcs)
        self.assertTrue(any("boundary" in e for e in validate_tangle(bad)))

    def test_rejects_missing_halfedge_incidence(self):
        t = valid()
        bad = OrientedTangle(t.tangle_id, t.boundary_order, t.crossings, t.arcs[:-1])
        self.assertTrue(any("exactly one" in e for e in validate_tangle(bad)))

    def test_rejects_invalid_overpair(self):
        t = valid()
        c = Crossing("c1", ("a", "b", "c", "d"), ("a", "z"), 1)
        bad = OrientedTangle(t.tangle_id, t.boundary_order, (c,), t.arcs)
        self.assertTrue(any("overpair" in e for e in validate_tangle(bad)))

    def test_rejects_adjacent_overpair_halfedges(self):\n        t = valid()\n        c = Crossing("c1", ("a", "b", "c", "d"), ("a", "b"), 1)\n        bad = OrientedTangle(t.tangle_id, t.boundary_order, (c,), t.arcs)\n        self.assertTrue(any("opposite halfedges" in e for e in validate_tangle(bad)))\n    def test_rejects_two_incoming_halfedges_on_one_strand(self):\n        t = valid()\n        arcs = (\n            OrientedArc("arc1", ("port", "N"), ("crossing", "a")),\n            OrientedArc("arc2", ("crossing", "b"), ("port", "E")),\n            OrientedArc("arc3", ("port", "S"), ("crossing", "c")),\n            OrientedArc("arc4", ("crossing", "d"), ("port", "W")),\n        )\n        bad = OrientedTangle(t.tangle_id, t.boundary_order, t.crossings, arcs)\n        self.assertTrue(any("incoming and one outgoing" in e for e in validate_tangle(bad)))\n    def test_rejects_invalid_sign(self):
        t = valid()
        c = Crossing("c1", ("a", "b", "c", "d"), ("a", "c"), 0)
        bad = OrientedTangle(t.tangle_id, t.boundary_order, (c,), t.arcs)
        self.assertTrue(any("sign" in e for e in validate_tangle(bad)))

    def test_rejects_unknown_port(self):
        t = valid()
        arcs = t.arcs[:-1] + (OrientedArc("arc4", ("crossing", "d"), ("port", "Q")),)
        bad = OrientedTangle(t.tangle_id, t.boundary_order, t.crossings, arcs)
        self.assertTrue(any("unknown boundary port" in e for e in validate_tangle(bad)))

if __name__ == "__main__":
    unittest.main()
