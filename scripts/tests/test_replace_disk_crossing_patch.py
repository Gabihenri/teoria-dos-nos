import unittest

from scripts.replace_disk_crossing_patch import replace_disk_crossing_patch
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


def annular_patch():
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


class TestReplaceDiskCrossingPatch(unittest.TestCase):
    def test_uses_computed_boundary_word_and_preserves_exterior(self):
        original = one_crossing()
        result = replace_disk_crossing_patch(
            original,
            ("c1",),
            (Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), -1),),
            (),
            ("e", "f", "g", "h"),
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

    def test_rejects_annular_patch_before_splicing(self):
        result = replace_disk_crossing_patch(
            annular_patch(),
            ("c1", "c2"),
            (Crossing("c3", ("i", "j", "k", "l"), ("i", "k"), 1),),
            (),
            ("i", "j", "k", "l"),
        )
        self.assertIsNone(result.tangle)
        self.assertTrue(any("not a connected genus-zero ribbon disk" in e for e in result.errors))

    def test_rejects_wrong_number_of_replacement_attachments(self):
        result = replace_disk_crossing_patch(
            one_crossing(),
            ("c1",),
            (Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), -1),),
            (),
            ("e", "f", "g"),
        )
        self.assertIsNone(result.tangle)
        self.assertTrue(any("same number of attachments" in e for e in result.errors))

    def test_rejects_repeated_replacement_attachment(self):
        result = replace_disk_crossing_patch(
            one_crossing(),
            ("c1",),
            (Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), -1),),
            (),
            ("e", "f", "g", "e"),
        )
        self.assertIsNone(result.tangle)
        self.assertTrue(any("must be distinct" in e for e in result.errors))


if __name__ == "__main__":
    unittest.main()
