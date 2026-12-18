import unittest

from scripts.patch_boundary_cycles import patch_boundary_report
from scripts.verify_oriented_tangle_transcription import (
    Crossing, OrientedArc, OrientedTangle, validate_tangle,
)


def one_crossing():
    return OrientedTangle(
        "one", ("N", "E", "S", "W"),
        (Crossing("c1", ("a", "b", "c", "d"), ("a", "c"), 1),),
        (
            OrientedArc("n", ("port", "N"), ("crossing", "a")),
            OrientedArc("e", ("crossing", "b"), ("port", "E")),
            OrientedArc("s", ("crossing", "c"), ("port", "S")),
            OrientedArc("w", ("port", "W"), ("crossing", "d")),
        ),
    )


def two_crossing():
    return OrientedTangle(
        "two", ("N", "E", "S", "W"),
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


def with_closed_selected_component():
    base = one_crossing()
    closed_crossings = (
        Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), 1),
        Crossing("c3", ("i", "j", "k", "l"), ("i", "k"), -1),
    )
    closed_arcs = (
        OrientedArc("loop_a", ("crossing", "e"), ("crossing", "i")),
        OrientedArc("loop_b", ("crossing", "k"), ("crossing", "g")),
        OrientedArc("loop_c", ("crossing", "f"), ("crossing", "j")),
        OrientedArc("loop_d", ("crossing", "l"), ("crossing", "h")),
    )
    return OrientedTangle(
        "base-plus-closed", base.boundary_order,
        base.crossings + closed_crossings, base.arcs + closed_arcs,
    )


class TestPatchBoundaryCycles(unittest.TestCase):
    def test_single_crossing_patch_has_one_boundary_cycle(self):
        report = patch_boundary_report(one_crossing(), ("c1",))
        self.assertEqual(report.boundary_cycles, (("a", "b", "c", "d"),))
        self.assertEqual(report.attachment_halfedges, ("a", "b", "c", "d"))
        self.assertEqual(report.attachment_orientations, (("a", "inward"), ("b", "outward"), ("c", "outward"), ("d", "inward")))
        self.assertEqual(report.internal_arc_ids, ())
        self.assertTrue(report.connected)
        self.assertEqual(report.components, 1)
        self.assertEqual(report.genus, 0)
        self.assertTrue(report.is_disk_neighborhood)

    def test_selected_crossing_submap_uses_only_its_own_boundary(self):
        report = patch_boundary_report(two_crossing(), ("c1",))
        self.assertEqual(report.boundary_cycles, (("a", "b", "c", "d"),))
        self.assertEqual(report.attachment_halfedges, ("a", "b", "c", "d"))
        self.assertEqual(report.internal_arc_ids, ())
        self.assertTrue(report.is_disk_neighborhood)

    def test_two_crossing_patch_records_internal_edges_and_boundary(self):
        tangle = two_crossing()
        self.assertEqual(validate_tangle(tangle), [])
        report = patch_boundary_report(tangle, ("c1", "c2"))
        self.assertEqual(set(report.internal_arc_ids), {"c1_to_c2", "c1_to_c2_other"})
        self.assertEqual(set(report.attachment_halfedges), {"a", "d", "f", "g"})
        self.assertEqual(
            sum(len(cycle) for cycle in report.boundary_cycles),
            len(report.attachment_halfedges),
        )
        self.assertEqual(report.components, 1)
        self.assertEqual(report.boundary_cycles, (("a", "d"), ("f", "g")))
        self.assertEqual(report.genus, 0)
        self.assertFalse(report.is_disk_neighborhood)

    def test_counts_boundary_cycles_without_external_attachments(self):
        report = patch_boundary_report(with_closed_selected_component(), ("c2", "c3"))
        self.assertEqual(report.attachment_halfedges, ())
        self.assertEqual(report.boundary_cycles, ((), ()))
        self.assertEqual(report.components, 1)
        self.assertEqual(report.genus, 1)
        self.assertFalse(report.is_disk_neighborhood)

    def test_rejects_duplicate_selected_crossings(self):
        with self.assertRaisesRegex(ValueError, "distinct"):
            patch_boundary_report(one_crossing(), ("c1", "c1"))

    def test_rejects_unknown_selected_crossing(self):
        with self.assertRaisesRegex(ValueError, "unknown"):
            patch_boundary_report(one_crossing(), ("missing",))

    def test_rejects_invalid_tangle(self):
        tangle = one_crossing()
        invalid = OrientedTangle(
            tangle.tangle_id, tangle.boundary_order[:-1], tangle.crossings, tangle.arcs
        )
        with self.assertRaisesRegex(ValueError, "invalid tangle"):
            patch_boundary_report(invalid, ("c1",))


if __name__ == "__main__":
    unittest.main()
