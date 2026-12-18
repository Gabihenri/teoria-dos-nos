import unittest
from fractions import Fraction as F

from scripts.verify_reidemeister_r1_geometry import (
    R1DiskCertificate,
    r1_crossing_determinant_sign,
    r1_disk_certificate_errors,
    r1_disk_certificate_intersection,
)


def valid_certificate():
    # Square disk [-1/2, 5/2] x [-1/2, 5/2].
    incoming = (F(-1, 2), F(3, 2))
    outgoing = (F(5, 2), F(1))
    return R1DiskCertificate(
        disk=(F(-1, 2), F(-1, 2), F(5, 2), F(5, 2)),
        incoming=incoming,
        outgoing=outgoing,
        before_path=(incoming, outgoing),
        after_path=(
            incoming, (F(0), F(2)), (F(2), F(0)),
            (F(0), F(0)), (F(2), F(2)), outgoing,
        ),
        exterior_before=(
            ((F(-2), F(0)), incoming),
            (outgoing, (F(3), F(0))),
        ),
        exterior_after=(
            ((F(-2), F(0)), incoming),
            (outgoing, (F(3), F(0))),
        ),
        over_segment_index=1,
    )


class TestExactR1DiskGeometry(unittest.TestCase):
    def test_accepts_explicit_rational_r1_curl(self):
        cert = valid_certificate()
        self.assertEqual(r1_disk_certificate_errors(cert), [])
        self.assertEqual(r1_disk_certificate_intersection(cert), (F(1), F(1)))
        self.assertEqual(r1_crossing_determinant_sign(cert), 1)

    def test_rejects_changed_exterior(self):
        cert = valid_certificate()
        changed = R1DiskCertificate(
            cert.disk, cert.incoming, cert.outgoing, cert.before_path,
            cert.after_path, cert.exterior_before,
            (((F(-2), F(1)), cert.incoming),) + cert.exterior_after[1:],
            cert.over_segment_index,
        )
        self.assertTrue(any("exterior diagram data changed" in e
                            for e in r1_disk_certificate_errors(changed)))

    def test_rejects_second_crossing(self):
        cert = valid_certificate()
        path = cert.after_path[:-1] + ((F(0), F(3, 2)), cert.outgoing)
        changed = R1DiskCertificate(
            cert.disk, cert.incoming, cert.outgoing, cert.before_path,
            path, cert.exterior_before, cert.exterior_after,
            cert.over_segment_index,
        )
        self.assertTrue(any("exactly one proper self-crossing" in e
                            for e in r1_disk_certificate_errors(changed)))

    def test_rejects_non_interior_vertex(self):
        cert = valid_certificate()
        path = (cert.incoming, (F(0), F(3)), *cert.after_path[2:])
        changed = R1DiskCertificate(
            cert.disk, cert.incoming, cert.outgoing, cert.before_path,
            path, cert.exterior_before, cert.exterior_after,
            cert.over_segment_index,
        )
        self.assertTrue(any("strictly inside disk" in e
                            for e in r1_disk_certificate_errors(changed)))


    def test_rejects_exterior_segment_crossing_disk_without_port(self):
        cert = valid_certificate()
        intrusion = ((F(-2), F(0)), (F(3), F(2)))
        changed_exterior = cert.exterior_before + (intrusion,)
        changed = R1DiskCertificate(
            cert.disk, cert.incoming, cert.outgoing, cert.before_path,
            cert.after_path, changed_exterior, changed_exterior,
            cert.over_segment_index,
        )
        self.assertTrue(any("exterior segment intersects the move disk" in e
                            for e in r1_disk_certificate_errors(changed)))

    def test_rejects_wrong_over_segment(self):
        cert = valid_certificate()
        changed = R1DiskCertificate(
            cert.disk, cert.incoming, cert.outgoing, cert.before_path,
            cert.after_path, cert.exterior_before, cert.exterior_after, 0,
        )
        self.assertTrue(any("over segment index" in e
                            for e in r1_disk_certificate_errors(changed)))


if __name__ == "__main__":
    unittest.main()
