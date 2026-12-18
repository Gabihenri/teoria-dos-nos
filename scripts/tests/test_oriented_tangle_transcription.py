import unittest
from scripts.verify_oriented_tangle_transcription import (
    Crossing, OrientedArc, OrientedTangle, validate_tangle,
    boundary_orientation_signature, boundary_connectivity_signature,
    closed_component_count,
    relative_boundary_errors, diagram_data_signature, diagram_data_errors,
    combinatorial_isomorphic, ribbon_surface_invariants,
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


def with_k5_ribbon_component():
    base = valid()
    base_crossing = Crossing("base", base.crossings[0].cyclic_order,
                             base.crossings[0].over_pair, 1)
    crossings = [base_crossing]
    outgoing = {
        v: [w for w in range(5) if w != v and (w - v) % 5 in (1, 2)]
        for v in range(5)
    }
    orders = {}
    for v in range(5):
        incoming = [w for w in range(5) if w != v and w not in outgoing[v]]
        order = tuple(f"h{v}_{w}" for w in outgoing[v] + incoming)
        orders[v] = order
        crossings.append(Crossing(f"K{v}", order, (order[0], order[2]), 1))

    arcs = list(base.arcs)
    for v in range(5):
        for w in range(v + 1, 5):
            if w in outgoing[v]:
                source, target = f"h{v}_{w}", f"h{w}_{v}"
            else:
                source, target = f"h{w}_{v}", f"h{v}_{w}"
            arcs.append(OrientedArc(f"k{v}_{w}", ("crossing", source),
                                    ("crossing", target)))
    return OrientedTangle("base-plus-K5", base.boundary_order,
                          tuple(crossings), tuple(arcs))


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

    def test_combinatorial_isomorphism_allows_internal_renaming(self):
        initial = two_crossing_tangle()
        crossing_names = {"c1": "X", "c2": "Y"}
        halfedge_names = {
            "a": "u1", "b": "u2", "c": "u3", "d": "u4",
            "e": "v1", "f": "v2", "g": "v3", "h": "v4",
        }
        renamed_crossings = tuple(
            Crossing(
                crossing_names[c.crossing_id],
                tuple(halfedge_names[h] for h in c.cyclic_order[2:] + c.cyclic_order[:2]),
                tuple(halfedge_names[h] for h in c.over_pair),
                c.sign,
            )
            for c in reversed(initial.crossings)
        )
        def rename_endpoint(endpoint):
            kind, label = endpoint
            return (kind, halfedge_names[label] if kind == "crossing" else label)
        renamed_arcs = tuple(
            OrientedArc(
                f"renamed-{i}",
                rename_endpoint(arc.source),
                rename_endpoint(arc.target),
            )
            for i, arc in enumerate(reversed(initial.arcs))
        )
        renamed = OrientedTangle(
            "renamed",
            initial.boundary_order,
            renamed_crossings,
            renamed_arcs,
        )
        self.assertEqual(validate_tangle(renamed), [])
        self.assertTrue(combinatorial_isomorphic(initial, renamed))

    def test_combinatorial_isomorphism_rejects_reflection(self):
        initial = valid()
        reflected = Crossing("other", ("a", "d", "c", "b"), ("a", "c"), 1)
        final = OrientedTangle(
            "reflected", initial.boundary_order, (reflected,), initial.arcs
        )
        self.assertFalse(combinatorial_isomorphic(initial, final))

    def test_combinatorial_isomorphism_fixes_boundary_labels(self):
        initial = valid()
        swapped_ports = OrientedTangle(
            "swapped-ports",
            ("E", "N", "S", "W"),
            initial.crossings,
            initial.arcs,
        )
        self.assertFalse(combinatorial_isomorphic(initial, swapped_ports))

    def test_ribbon_surface_invariants_for_tree_tangle(self):
        data = ribbon_surface_invariants(valid())
        self.assertEqual(data, {
            "vertices": 5,
            "edges": 4,
            "boundary_cycles": 1,
            "components": 1,
            "euler_characteristic": 1,
            "genus": 0,
        })

    def test_ribbon_surface_detects_positive_genus_rotation_system(self):
        tangle = with_k5_ribbon_component()
        self.assertEqual(validate_tangle(tangle), [])
        data = ribbon_surface_invariants(tangle)
        self.assertEqual(data["genus"], 2)
        self.assertEqual(
            data["euler_characteristic"],
            2 * data["components"] - 2 * data["genus"] - data["boundary_cycles"],
        )

    def test_combinatorial_isomorphism_preserves_ribbon_surface_invariants(self):
        initial = two_crossing_tangle()
        renamed_crossings = tuple(
            Crossing(f"renamed-{i}",
                     tuple(f"new-{h}" for h in c.cyclic_order[1:] + c.cyclic_order[:1]),
                     tuple(f"new-{h}" for h in c.over_pair), c.sign)
            for i, c in enumerate(reversed(initial.crossings))
        )
        mapping = {h: f"new-{h}" for c in initial.crossings for h in c.cyclic_order}
        renamed_arcs = tuple(
            OrientedArc(f"edge-{i}",
                        (kind_s, mapping[label_s] if kind_s == "crossing" else label_s),
                        (kind_t, mapping[label_t] if kind_t == "crossing" else label_t))
            for i, arc in enumerate(reversed(initial.arcs))
            for kind_s, label_s in (arc.source,)
            for kind_t, label_t in (arc.target,)
        )
        renamed = OrientedTangle("renamed", initial.boundary_order,
                                 renamed_crossings, renamed_arcs)
        self.assertTrue(combinatorial_isomorphic(initial, renamed))
        self.assertEqual(ribbon_surface_invariants(initial),
                         ribbon_surface_invariants(renamed))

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
