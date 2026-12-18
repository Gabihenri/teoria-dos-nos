import unittest

from scripts.audit_disk_patch_gluing import audit_disk_patch_gluing
from scripts.verify_oriented_tangle_transcription import Crossing, OrientedArc, OrientedTangle


def original():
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


class TestDiskPatchGluingAudit(unittest.TestCase):
    def test_certifies_cyclic_match_and_directed_exterior_slots(self):
        audit = audit_disk_patch_gluing(
            original(), ("c1",),
            (Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), -1),),
            (), ("a", "e"),
        )
        self.assertEqual(audit.errors, ())
        cert = audit.certificate
        self.assertIsNotNone(cert)
        self.assertTrue(cert.orientation_preserving_cyclic_match)
        self.assertTrue(cert.directed_exterior_incidence_preserved)
        self.assertEqual(cert.attachment_map, (
            ("a", "e"), ("b", "f"), ("c", "g"), ("d", "h")
        ))
        self.assertEqual(cert.exterior_incidence, (
            ("n", "target", "a"), ("e", "source", "b"),
            ("s", "source", "c"), ("w", "target", "d"),
        ))
        self.assertEqual(cert.mapped_exterior_incidence, (
            ("n", "target", "e"), ("e", "source", "f"),
            ("s", "source", "g"), ("w", "target", "h"),
        ))

    def test_rejects_anchor_not_on_boundary(self):
        audit = audit_disk_patch_gluing(
            original(), ("c1",),
            (Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), -1),),
            (), ("not-a", "e"),
        )
        self.assertIsNone(audit.certificate)
        self.assertTrue(audit.errors)

    def test_rejects_replacement_boundary_count_mismatch(self):
        crossings = (
            Crossing("x", ("i", "j", "k", "l"), ("i", "k"), 1),
            Crossing("y", ("m", "n", "o", "p"), ("m", "o"), -1),
        )
        arcs = (OrientedArc("xy", ("crossing", "k"), ("crossing", "m")),)
        audit = audit_disk_patch_gluing(
            original(), ("c1",), crossings, arcs, ("a", "i")
        )
        self.assertIsNone(audit.certificate)
        self.assertTrue(audit.errors)


if __name__ == "__main__":
    unittest.main()
