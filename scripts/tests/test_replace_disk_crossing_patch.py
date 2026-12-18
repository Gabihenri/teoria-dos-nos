
import unittest

from scripts.patch_boundary_cycles import patch_boundary_report_from_patch
from scripts.replace_disk_crossing_patch import replace_disk_crossing_patch
from scripts.verify_oriented_tangle_transcription import Crossing, OrientedArc, OrientedTangle, validate_tangle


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


def annular_patch():
    return (
        (Crossing("x", ("i", "j", "k", "l"), ("i", "k"), 1),
         Crossing("y", ("m", "n", "o", "p"), ("m", "o"), -1)),
        (OrientedArc("xy1", ("crossing", "k"), ("crossing", "m")),
         OrientedArc("xy2", ("crossing", "j"), ("crossing", "p"))),
    )


def tree_patch():
    return (
        (Crossing("x", ("i", "j", "k", "l"), ("i", "k"), 1),
         Crossing("y", ("m", "n", "o", "p"), ("m", "o"), -1)),
        (OrientedArc("xy", ("crossing", "k"), ("crossing", "m")),),
    )


class TestReplaceDiskCrossingPatch(unittest.TestCase):
    def test_computes_both_boundaries_and_uses_anchor(self):
        original = one_crossing()
        replacement_crossings = (Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), -1),)
        report = patch_boundary_report_from_patch(replacement_crossings, ())
        self.assertEqual(report.boundary_cycles, (("e", "f", "g", "h"),))
        result = replace_disk_crossing_patch(
            original, ("c1",), replacement_crossings, (), ("a", "e")
        )
        self.assertEqual(result.errors, ())
        self.assertIsNotNone(result.tangle)
        self.assertEqual(validate_tangle(result.tangle), [])
        self.assertTrue(result.preserved_exterior_arcs)
        self.assertTrue(result.preserved_boundary_order)
        self.assertEqual(
            tuple((a.arc_id, a.source, a.target) for a in result.tangle.arcs),
            (
                ("n", ("port", "N"), ("crossing", "e")),
                ("e", ("crossing", "f"), ("port", "E")),
                ("s", ("crossing", "g"), ("port", "S")),
                ("w", ("port", "W"), ("crossing", "h")),
            ),
        )

    def test_rejects_annular_original_patch(self):
        result = replace_disk_crossing_patch(
            annular_tangle(), ("c1", "c2"),
            (Crossing("z", ("q", "r", "s", "t"), ("q", "s"), 1),),
            (), ("a", "q"),
        )
        self.assertIsNone(result.tangle)
        self.assertTrue(any("original patch is not" in e for e in result.errors), msg=repr(result.errors))

    def test_rejects_annular_replacement_patch(self):
        original = one_crossing()
        crossings, arcs = annular_patch()
        result = replace_disk_crossing_patch(original, ("c1",), crossings, arcs, ("a", "i"))
        self.assertIsNone(result.tangle)
        self.assertTrue(any("replacement patch is not" in e for e in result.errors), msg=repr(result.errors))

    def test_rejects_different_attachment_counts(self):
        original = one_crossing()
        crossings, arcs = tree_patch()
        result = replace_disk_crossing_patch(original, ("c1",), crossings, arcs, ("a", "i"))
        self.assertIsNone(result.tangle)
        self.assertTrue(any("different attachment counts" in e for e in result.errors))

    def test_rejects_anchor_not_on_computed_boundaries(self):
        result = replace_disk_crossing_patch(
            one_crossing(), ("c1",),
            (Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), -1),),
            (), ("missing", "e"),
        )
        self.assertIsNone(result.tangle)
        self.assertTrue(any("attachment anchor" in e for e in result.errors))

    def test_rejects_reused_internal_halfedge(self):
        crossings, _ = tree_patch()
        invalid_arcs = (
            OrientedArc("xy1", ("crossing", "k"), ("crossing", "m")),
            OrientedArc("xy2", ("crossing", "k"), ("crossing", "n")),
        )
        with self.assertRaisesRegex(ValueError, "more than one internal arc"):
            patch_boundary_report_from_patch(crossings, invalid_arcs)


def annular_tangle():
    return OrientedTangle(
        "annular", ("N", "E", "S", "W"),
        (
            Crossing("c1", ("a", "b", "c", "d"), ("a", "c"), 1),
            Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), -1),
        ),
        (
            OrientedArc("n", ("port", "N"), ("crossing", "a")),
            OrientedArc("c1c2", ("crossing", "c"), ("crossing", "e")),
            OrientedArc("s", ("crossing", "g"), ("port", "S")),
            OrientedArc("w", ("port", "W"), ("crossing", "d")),
            OrientedArc("other", ("crossing", "b"), ("crossing", "h")),
            OrientedArc("e", ("crossing", "f"), ("port", "E")),
        ),
    )


if __name__ == "__main__":
    unittest.main()
