import unittest
from fractions import Fraction as F

from scripts.verify_reidemeister_r2_geometry import (
    R2DiskCertificate,
    r2_crossing_determinant_signs,
    r2_disk_certificate_crossings,
    r2_disk_certificate_errors,
)


def valid_certificate():
    return R2DiskCertificate(
        disk=(F(-2), F(-2), F(2), F(2)),
        p_start=(F(-2), F(0)),
        p_end=(F(2), F(0)),
        q_start=(F(-2), F(-1)),
        q_end=(F(2), F(-1)),
        before_p=((F(-2), F(0)), (F(0), F(0)), (F(2), F(0))),
        before_q=((F(-2), F(-1)), (F(2), F(-1))),
        after_p=((F(-2), F(0)), (F(0), F(0)), (F(2), F(0))),
        after_q=(
            (F(-2), F(-1)), (F(-1), F(1)),
            (F(1), F(1)), (F(2), F(-1)),
        ),
        exterior_before=(
            ((F(-3), F(0)), (F(-2), F(0))),
            ((F(2), F(0)), (F(3), F(0))),
            ((F(-3), F(-1)), (F(-2), F(-1))),
            ((F(2), F(-1)), (F(3), F(-1))),
        ),
        exterior_after=(
            ((F(-3), F(0)), (F(-2), F(0))),
            ((F(2), F(0)), (F(3), F(0))),
            ((F(-3), F(-1)), (F(-2), F(-1))),
            ((F(2), F(-1)), (F(3), F(-1))),
        ),
        over_strand="P",
    )


class TestExactR2DiskGeometry(unittest.TestCase):
    def test_accepts_rational_r2_bigon(self):
        cert = valid_certificate()
        self.assertEqual(r2_disk_certificate_errors(cert), [])
        self.assertEqual(r2_disk_certificate_crossings(cert), ((F(-3, 2), F(0)), (F(3, 2), F(0))))
        self.assertEqual(r2_crossing_determinant_signs(cert), (1, -1))

    def test_rejects_mutual_crossing_before_move(self):
        cert = valid_certificate()
        changed = R2DiskCertificate(
            cert.disk, cert.p_start, cert.p_end, cert.q_start, cert.q_end,
            cert.before_p, cert.after_q, cert.after_p, cert.after_q,
            cert.exterior_before, cert.exterior_after, cert.over_strand,
        )
        self.assertTrue(any("before strands must be disjoint" in e
                            for e in r2_disk_certificate_errors(changed)))

    def test_rejects_changed_exterior(self):
        cert = valid_certificate()
        changed = R2DiskCertificate(
            cert.disk, cert.p_start, cert.p_end, cert.q_start, cert.q_end,
            cert.before_p, cert.before_q, cert.after_p, cert.after_q,
            cert.exterior_before, cert.exterior_after[:-1], cert.over_strand,
        )
        self.assertTrue(any("exterior diagram data changed" in e
                            for e in r2_disk_certificate_errors(changed)))

    def test_rejects_only_one_crossing(self):
        cert = valid_certificate()
        changed = R2DiskCertificate(
            cert.disk, cert.p_start, cert.p_end, cert.q_start, cert.q_end,
            cert.before_p, cert.before_q, cert.after_p,
            ((F(-2), F(-1)), (F(-1), F(1)), (F(2), F(1))),
            cert.exterior_before, cert.exterior_after, cert.over_strand,
        )
        self.assertTrue(any("exactly two proper crossings" in e
                            for e in r2_disk_certificate_errors(changed)))


    def test_rejects_adjacent_collinear_backtrack(self):
        cert = valid_certificate()
        backtracking_p = (
            (F(-2), F(0)), (F(0), F(0)),
            (F(-1), F(0)), (F(2), F(0)),
        )
        changed = R2DiskCertificate(
            cert.disk, cert.p_start, cert.p_end, cert.q_start, cert.q_end,
            backtracking_p, cert.before_q, cert.after_p, cert.after_q,
            cert.exterior_before, cert.exterior_after, cert.over_strand,
        )
        self.assertTrue(any("adjacent collinear backtrack" in e
                            for e in r2_disk_certificate_errors(changed)))

    def test_rejects_invalid_over_strand_label(self):
        cert = valid_certificate()
        # The over-strand selector is a required, typed part of the certificate.
        changed = R2DiskCertificate(
            cert.disk, cert.p_start, cert.p_end, cert.q_start, cert.q_end,
            cert.before_p, cert.before_q, cert.after_p, cert.after_q,
            cert.exterior_before, cert.exterior_after, "invalid",
        )
        self.assertTrue(any("over_strand" in e for e in r2_disk_certificate_errors(changed)))

    def test_rejects_exterior_intrusion(self):
        cert = valid_certificate()
        intrusion = ((F(-2), F(0)), (F(0), F(0)))
        ext = cert.exterior_before + (intrusion,)
        changed = R2DiskCertificate(
            cert.disk, cert.p_start, cert.p_end, cert.q_start, cert.q_end,
            cert.before_p, cert.before_q, cert.after_p, cert.after_q,
            ext, ext, cert.over_strand,
        )
        self.assertTrue(any("beyond its marked port" in e
                            for e in r2_disk_certificate_errors(changed)))


if __name__ == "__main__":
    unittest.main()
