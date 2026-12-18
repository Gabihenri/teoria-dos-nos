import unittest
from scripts.verify_oriented_tangle_transcription import (
    Crossing, OrientedArc, OrientedTangle, validate_tangle,
    boundary_orientation_signature, boundary_connectivity_signature,
    closed_component_count,
    relative_boundary_errors, diagram_data_signature, diagram_data_errors,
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
            OrientedArc("arc4", ("port", "W"), ("crossing", "d")),
        ),
    )

def two_crossing_tangle():
    return OrientedTangle(
        "two-crossings",
        ("N", "E", "S", "W"),
        (
            Crossing("c1", ("a", "b", "c", "d"), ("a", "c"), 1),
            Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), -1),
        ),
        (
            OrientedArc("n_to_c1", ("port", "N"), ("crossing", "a")),
            OrientedArc("c1_to_c2", ("crossing", "c"), ("crossing", "e")),
            OrientedArc("c2_to_s", ("crossing", "g"), ("port", "S")),
            OrientedArc("w_to_c1", ("port", "W"), ("crossing", "d")),
            OrientedArc("c1_to_c2_other", ("crossing", "b"), ("crossing", "h")),
            OrientedArc("c2_to_e", ("crossing", "f"), ("port", "E")),
        ),
    )


def with_two_closed_components():
    base = valid()
    closed_crossings = (
        Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), 1),
        Crossing("c3", ("i", "j", "k", "l"), ("i", "k"), -1),
    )
    closed_arcs = (
        OrientedArc("loop1_a", ("crossing", "e"), ("crossing", "i")),
        OrientedArc("loop1_b", ("crossing", "k"), ("crossing", "g")),
        OrientedArc("loop2_a", ("crossing", "f"), ("crossing", "j")),
        OrientedArc("loop2_b", ("crossing", "l"), ("crossing", "h")),
    )
    return OrientedTangle(
        "with-two-closed-components",
        base.boundary_order,
        base.crossings + closed_crossings,
        base.arcs + closed_arcs,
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

    def test_rejects_adjacent_overpair_halfedges(self):
        t = valid()
        c = Crossing("c1", ("a", "b", "c", "d"), ("a", "b"), 1)
        bad = OrientedTangle(t.tangle_id, t.boundary_order, (c,), t.arcs)
        self.assertTrue(any("opposite halfedges" in e for e in validate_tangle(bad)))
    def test_rejects_two_incoming_halfedges_on_one_strand(self):
        t = valid()
        arcs = (
            OrientedArc("arc1", ("port", "N"), ("crossing", "a")),
            OrientedArc("arc2", ("crossing", "b"), ("port", "E")),
            OrientedArc("arc3", ("port", "S"), ("crossing", "c")),
            OrientedArc("arc4", ("crossing", "d"), ("port", "W")),
        )
        bad = OrientedTangle(t.tangle_id, t.boundary_order, t.crossings, arcs)
        self.assertTrue(any("incoming and one outgoing" in e for e in validate_tangle(bad)))
    def test_rejects_halfedge_labels_reused_between_crossings(self):
        t = valid()
        crossings = t.crossings + (Crossing("c2", ("a", "b", "c", "d"), ("a", "c"), -1),)
        bad = OrientedTangle(t.tangle_id, t.boundary_order, crossings, t.arcs)
        errors = validate_tangle(bad)
        self.assertTrue(any("globally unique" in e for e in errors))


    def test_boundary_connectivity_traces_through_multiple_crossings(self):
        self.assertEqual(
            validate_tangle(two_crossing_tangle()),
            [],
        )
        self.assertEqual(
            boundary_connectivity_signature(two_crossing_tangle()),
            (("N", "S"), ("W", "E")),
        )

    def test_boundary_signature_records_oriented_endpoints_in_cyclic_order(self):
        self.assertEqual(
            boundary_orientation_signature(valid()),
            (("N", "outgoing"), ("E", "incoming"), ("S", "incoming"), ("W", "outgoing")),
        )

    def test_boundary_connectivity_traces_strand_pairing(self):
        self.assertEqual(
            boundary_connectivity_signature(valid()),
            (("N", "S"), ("W", "E")),
        )

    def test_relative_boundary_check_rejects_changed_strand_pairing(self):
        initial = valid()
        changed_crossing = Crossing(
            "c1", ("a", "c", "b", "d"), ("a", "b"), 1
        )
        final = OrientedTangle(
            "final",
            initial.boundary_order,
            (changed_crossing,),
            initial.arcs,
        )
        self.assertEqual(
            boundary_orientation_signature(initial),
            boundary_orientation_signature(final),
        )
        errors = relative_boundary_errors(initial, final)
        self.assertTrue(any("boundary connectivity differs" in e for e in errors), errors)

    def test_crossing_signs_alone_do_not_determine_relative_boundary_class(self):
        initial = valid()
        changed_crossing = Crossing(
            "c1", ("a", "c", "b", "d"), ("a", "b"), 1
        )
        final = OrientedTangle(
            "same-sign-different-connectivity",
            initial.boundary_order,
            (changed_crossing,),
            initial.arcs,
        )

        initial_signs = tuple(c.sign for c in initial.crossings)
        final_signs = tuple(c.sign for c in final.crossings)
        self.assertEqual(initial_signs, final_signs)
        self.assertEqual(
            boundary_orientation_signature(initial),
            boundary_orientation_signature(final),
        )
        self.assertNotEqual(
            boundary_connectivity_signature(initial),
            boundary_connectivity_signature(final),
        )
        errors = relative_boundary_errors(initial, final)
        self.assertTrue(
            any("boundary connectivity differs" in e for e in errors), errors
        )

    def test_diagram_data_signature_ignores_arc_ids_and_cyclic_start(self):
        initial = valid()
        crossing = Crossing("c1", ("c", "d", "a", "b"), ("a", "c"), 1)
        renamed_arcs = tuple(
            OrientedArc(f"renamed-{i}", arc.source, arc.target)
            for i, arc in enumerate(initial.arcs)
        )
        equivalent_encoding = OrientedTangle(
            "renamed-encoding", initial.boundary_order, (crossing,), renamed_arcs
        )
        self.assertEqual(
            diagram_data_signature(initial),
            diagram_data_signature(equivalent_encoding),
        )
        self.assertEqual(diagram_data_errors(initial, equivalent_encoding), [])

    def test_diagram_data_comparator_detects_over_under_change(self):
        initial = valid()
        changed = Crossing("c1", ("a", "b", "c", "d"), ("b", "d"), 1)
        final = OrientedTangle(
            "changed-over-under", initial.boundary_order, (changed,), initial.arcs
        )
        self.assertEqual(
            boundary_connectivity_signature(initial),
            boundary_connectivity_signature(final),
        )
        errors = diagram_data_errors(initial, final)
        self.assertTrue(
            any("over/under assignment" in error for error in errors), errors
        )

    def test_diagram_data_comparator_does_not_identify_mirrored_rotation(self):
        initial = valid()
        mirrored = Crossing("c1", ("a", "d", "c", "b"), ("a", "c"), 1)
        final = OrientedTangle(
            "mirrored-rotation", initial.boundary_order, (mirrored,), initial.arcs
        )
        errors = diagram_data_errors(initial, final)
        self.assertTrue(any("crossing rotation" in error for error in errors), errors)

    def test_closed_components_are_counted_and_compared(self):
        base = valid()
        augmented = with_two_closed_components()
        self.assertEqual(validate_tangle(augmented), [])
        self.assertEqual(boundary_connectivity_signature(base),
                         boundary_connectivity_signature(augmented))
        self.assertEqual(closed_component_count(base), 0)
        self.assertEqual(closed_component_count(augmented), 2)
        errors = relative_boundary_errors(base, augmented)
        self.assertTrue(any("closed component count differs" in e for e in errors), errors)

    def test_relative_boundary_check_accepts_same_boundary_data(self):
        initial = valid()
        final = OrientedTangle(
            "final",
            initial.boundary_order,
            initial.crossings,
            initial.arcs,
        )
        self.assertEqual(relative_boundary_errors(initial, final), [])

    def test_relative_boundary_check_rejects_reversed_endpoint_orientation(self):
        initial = valid()
        arcs = (
            OrientedArc("arc1", ("crossing", "a"), ("port", "N")),
            initial.arcs[1],
            OrientedArc("arc3", ("port", "S"), ("crossing", "c")),
            initial.arcs[3],
        )
        final = OrientedTangle(
            "final", initial.boundary_order, initial.crossings, arcs
        )
        errors = relative_boundary_errors(initial, final)
        self.assertTrue(any("boundary endpoint signature differs" in e for e in errors), errors)

    def test_rejects_invalid_sign(self):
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
