import unittest

from scripts.verify_reidemeister_patch import (
    PatchInterface,
    ReidemeisterPatchCertificate,
    patch_interface_errors,
)


class TestReidemeisterPatchInterface(unittest.TestCase):
    def setUp(self):
        self.exterior = (("arc", "outside-1", "outside-2"),)
        self.attachments = ("north-in", "east-out", "south-in", "west-out")

    def interface(self, attachments=None, exterior=None, crossings=0):
        return PatchInterface(
            self.attachments if attachments is None else attachments,
            self.exterior if exterior is None else exterior,
            crossings,
        )

    def test_r3_interface_preserves_boundary_and_exterior(self):
        cert = ReidemeisterPatchCertificate(
            "R3", self.interface(crossings=3), self.interface(crossings=3)
        )
        self.assertEqual(patch_interface_errors(cert), [])

    def test_rejects_changed_attachment_order(self):
        changed = ("north-in", "south-in", "east-out", "west-out")
        cert = ReidemeisterPatchCertificate(
            "R3", self.interface(), self.interface(attachments=changed)
        )
        self.assertTrue(any("attachment order" in e for e in patch_interface_errors(cert)))

    def test_rejects_changed_exterior(self):
        cert = ReidemeisterPatchCertificate(
            "R1", self.interface(crossings=0),
            self.interface(exterior=(("arc", "modified"),), crossings=1),
        )
        self.assertTrue(any("exterior diagram" in e for e in patch_interface_errors(cert)))

    def test_rejects_wrong_local_crossing_delta(self):
        cert = ReidemeisterPatchCertificate(
            "R2", self.interface(crossings=1), self.interface(crossings=2)
        )
        self.assertTrue(any("crossing-count change" in e for e in patch_interface_errors(cert)))

    def test_rejects_repeated_attachment_id(self):
        repeated = ("north-in", "north-in", "south-in")
        cert = ReidemeisterPatchCertificate(
            "R1", self.interface(attachments=repeated),
            self.interface(attachments=repeated, crossings=1),
        )
        self.assertTrue(any("distinct" in e for e in patch_interface_errors(cert)))


if __name__ == "__main__":
    unittest.main()
