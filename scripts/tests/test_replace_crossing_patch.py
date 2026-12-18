import unittest

from scripts.replace_crossing_patch import (
    CrossingPatchReplacement, replace_crossing_patch,
)
from scripts.verify_oriented_tangle_transcription import (
    Crossing, OrientedArc, OrientedTangle, validate_tangle,
)


def fixture():
    return OrientedTangle(
        "patch-fixture", ("N", "E", "S", "W"),
        (Crossing("c1", ("a", "b", "c", "d"), ("a", "c"), 1),),
        (
            OrientedArc("arc1", ("port", "N"), ("crossing", "a")),
            OrientedArc("arc2", ("crossing", "b"), ("port", "E")),
            OrientedArc("arc3", ("crossing", "c"), ("port", "S")),
            OrientedArc("arc4", ("port", "W"), ("crossing", "d")),
        ),
    )


def replacement(**overrides):
    values = dict(
        selected_crossing_ids=("c1",),
        replacement_crossings=(
            Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), -1),
        ),
        replacement_internal_arcs=(),
        attachment_map=(("a", "e"), ("b", "f"), ("c", "g"), ("d", "h")),
    )
    values.update(overrides)
    return CrossingPatchReplacement(**values)


class TestCrossingPatchReplacement(unittest.TestCase):
    def test_replaces_crossing_and_preserves_exterior_arcs(self):
        original = fixture()
        result = replace_crossing_patch(original, replacement())
        self.assertEqual(result.errors, ())
        self.assertIsNotNone(result.tangle)
        self.assertEqual(validate_tangle(result.tangle), [])
        self.assertEqual(tuple(c.crossing_id for c in result.tangle.crossings), ("c2",))
        self.assertEqual(result.tangle.boundary_order, original.boundary_order)
        self.assertTrue(result.preserved_exterior_arcs)
        self.assertTrue(result.preserved_boundary_order)
        self.assertEqual(
            tuple((a.arc_id, a.source, a.target) for a in result.tangle.arcs),
            (
                ("arc1", ("port", "N"), ("crossing", "e")),
                ("arc2", ("crossing", "f"), ("port", "E")),
                ("arc3", ("crossing", "g"), ("port", "S")),
                ("arc4", ("port", "W"), ("crossing", "h")),
            ),
        )

    def test_rejects_wrong_attachment_word_order(self):
        bad = replacement(attachment_map=(
            ("b", "f"), ("a", "e"), ("c", "g"), ("d", "h")
        ))
        result = replace_crossing_patch(fixture(), bad)
        self.assertIsNone(result.tangle)
        self.assertTrue(any("ordered patch interface" in e for e in result.errors))

    def test_rejects_noninjective_attachment_map(self):
        bad = replacement(attachment_map=(
            ("a", "e"), ("b", "e"), ("c", "g"), ("d", "h")
        ))
        result = replace_crossing_patch(fixture(), bad)
        self.assertIsNone(result.tangle)
        self.assertTrue(any("one-to-one" in e for e in result.errors))

    def test_rejects_missing_replacement_halfedge_incidence(self):
        bad = replacement(attachment_map=(("a", "e"), ("b", "f"), ("c", "g"), ("d", "e")))
        result = replace_crossing_patch(fixture(), bad)
        self.assertIsNone(result.tangle)
        self.assertTrue(result.errors)

    def test_rejects_unknown_selected_crossing(self):
        bad = replacement(selected_crossing_ids=("missing",))
        result = replace_crossing_patch(fixture(), bad)
        self.assertIsNone(result.tangle)
        self.assertTrue(any("unknown selected" in e for e in result.errors))

    def test_rejects_replacement_id_collision(self):
        bad = replacement(replacement_crossings=(
            Crossing("c1", ("e", "f", "g", "h"), ("e", "g"), -1),
        ))
        result = replace_crossing_patch(fixture(), bad)
        self.assertIsNone(result.tangle)
        self.assertTrue(any("must not reuse selected IDs" in e for e in result.errors))

    def test_rejects_global_invalidity_after_splice(self):
        bad = replacement(replacement_crossings=(
            Crossing("c2", ("e", "f", "g", "h"), ("e", "f"), -1),
        ))
        result = replace_crossing_patch(fixture(), bad)
        self.assertIsNone(result.tangle)
        self.assertTrue(any("invalid global tangle" in e for e in result.errors))


if __name__ == "__main__":
    unittest.main()
