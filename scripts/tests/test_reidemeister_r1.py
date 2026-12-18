import unittest

from scripts.verify_reidemeister_r1 import R1CurlPatch, r1_curl_patch_errors


class TestCombinatorialR1CurlPattern(unittest.TestCase):
    def valid_patch(self):
        # The loop joins adjacent germs a,b. The other two germs c,d
        # connect to the incoming and outgoing exterior attachments.
        return R1CurlPatch(
            cyclic_order=("a", "b", "c", "d"),
            over_pair=("a", "c"),
            loop_pair=("a", "b"),
            incoming_attachment="left-in",
            incoming_halfedge="c",
            outgoing_attachment="right-out",
            outgoing_halfedge="d",
            crossing_sign=1,
        )

    def test_accepts_adjacent_loop_pair_and_opposite_crossing_strands(self):
        self.assertEqual(r1_curl_patch_errors(self.valid_patch()), [])

    def test_rejects_opposite_loop_pair(self):
        patch = self.valid_patch()
        patch = R1CurlPatch(
            patch.cyclic_order, patch.over_pair, ("a", "c"),
            patch.incoming_attachment, patch.incoming_halfedge,
            patch.outgoing_attachment, patch.outgoing_halfedge,
            patch.crossing_sign,
        )
        self.assertTrue(any("adjacent" in e for e in r1_curl_patch_errors(patch)))

    def test_rejects_non_opposite_over_pair(self):
        patch = self.valid_patch()
        patch = R1CurlPatch(
            patch.cyclic_order, ("a", "b"), patch.loop_pair,
            patch.incoming_attachment, patch.incoming_halfedge,
            patch.outgoing_attachment, patch.outgoing_halfedge,
            patch.crossing_sign,
        )
        self.assertTrue(any("over_pair must be opposite" in e for e in r1_curl_patch_errors(patch)))


    def test_rejects_exterior_halfedge_not_attached_to_patch_boundary(self):
        patch = self.valid_patch()
        patch = R1CurlPatch(
            patch.cyclic_order, patch.over_pair, patch.loop_pair,
            patch.incoming_attachment, "a",
            patch.outgoing_attachment, patch.outgoing_halfedge,
            patch.crossing_sign,
        )
        self.assertTrue(any("non-loop halfedges" in e for e in r1_curl_patch_errors(patch)))

    def test_rejects_invalid_sign(self):
        patch = self.valid_patch()
        patch = R1CurlPatch(
            patch.cyclic_order, patch.over_pair, patch.loop_pair,
            patch.incoming_attachment, patch.incoming_halfedge,
            patch.outgoing_attachment, patch.outgoing_halfedge, 0,
        )
        self.assertTrue(any("crossing sign" in e for e in r1_curl_patch_errors(patch)))


if __name__ == "__main__":
    unittest.main()
