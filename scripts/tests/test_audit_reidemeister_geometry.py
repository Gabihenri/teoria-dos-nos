import unittest
from fractions import Fraction as F

from scripts.audit_reidemeister_geometry import audit_reidemeister_geometry
from scripts.verify_reidemeister_r1_geometry import R1DiskCertificate
from scripts.verify_reidemeister_r2_geometry import R2DiskCertificate
from scripts.verify_reidemeister_r3_geometry import R3BraidCertificate


def r1():
    a=(F(-1,2),F(3,2)); b=(F(5,2),F(1))
    return R1DiskCertificate(
        (F(-1,2),F(-1,2),F(5,2),F(5,2)),a,b,(a,b),
        (a,(F(0),F(2)),(F(2),F(0)),(F(0),F(0)),(F(2),F(2)),b),
        (((F(-2),F(0)),a),(b,(F(3),F(0)))),
        (((F(-2),F(0)),a),(b,(F(3),F(0)))),1)


def r2():
    return R2DiskCertificate(
        (F(-2),F(-2),F(2),F(2)),(F(-2),F(0)),(F(2),F(0)),
        (F(-2),F(-1)),(F(2),F(-1)),
        ((F(-2),F(0)),(F(0),F(0)),(F(2),F(0))),
        ((F(-2),F(-1)),(F(2),F(-1))),
        ((F(-2),F(0)),(F(0),F(0)),(F(2),F(0))),
        ((F(-2),F(-1)),(F(-1),F(1)),(F(1),F(1)),(F(2),F(-1))),
        (((F(-3),F(0)),(F(-2),F(0))),((F(2),F(0)),(F(3),F(0))),
         ((F(-3),F(-1)),(F(-2),F(-1))),((F(2),F(-1)),(F(3),F(-1)))),
        (((F(-3),F(0)),(F(-2),F(0))),((F(2),F(0)),(F(3),F(0))),
         ((F(-3),F(-1)),(F(-2),F(-1))),((F(2),F(-1)),(F(3),F(-1)))),"P")


def r3():
    before=(
        ("A",((F(-1),F(0)),(F(0),F(2)),(F(1),F(4)),(F(1),F(6)))),
        ("B",((F(0),F(0)),(F(-1),F(2)),(F(-1),F(4)),(F(0),F(6)))),
        ("C",((F(1),F(0)),(F(1),F(2)),(F(0),F(4)),(F(-1),F(6)))),
    )
    after=(
        ("A",((F(-1),F(0)),(F(-1),F(2)),(F(0),F(4)),(F(1),F(6)))),
        ("B",((F(0),F(0)),(F(1),F(2)),(F(1),F(4)),(F(0),F(6)))),
        ("C",((F(1),F(0)),(F(0),F(2)),(F(-1),F(4)),(F(-1),F(6)))),
    )
    ext=tuple((n,(((p[0][0],F(-1)),p[0]),(p[-1],(p[-1][0],F(7))))) for n,p in before)
    return R3BraidCertificate((F(-2),F(0),F(2),F(6)),before,after,ext,ext,
        ((("A","B"),"A"),(("A","C"),"A"),(("B","C"),"B")))


class TestUnifiedReidemeisterGeometryAudit(unittest.TestCase):
    def test_r1_normalized_summary(self):
        result=audit_reidemeister_geometry("r1",r1())
        self.assertTrue(result.valid,result.errors)
        self.assertEqual((result.crossing_count_before,result.crossing_count_after),(0,1))
        self.assertEqual(result.signs_after,(1,))
        self.assertTrue(result.attachments_preserved)
        self.assertTrue(result.exterior_preserved)

    def test_r2_normalized_summary(self):
        result=audit_reidemeister_geometry("R2",r2())
        self.assertTrue(result.valid,result.errors)
        self.assertEqual((result.crossing_count_before,result.crossing_count_after),(0,2))
        self.assertEqual(result.signs_after,(1,-1))
        self.assertTrue(result.attachments_preserved)
        self.assertTrue(result.exterior_preserved)

    def test_r3_normalized_summary(self):
        result=audit_reidemeister_geometry("R3",r3())
        self.assertTrue(result.valid,result.errors)
        self.assertEqual((result.crossing_count_before,result.crossing_count_after),(3,3))
        self.assertEqual(result.signs_before,(1,1,1))
        self.assertEqual(result.signs_after,(1,1,1))
        self.assertEqual(result.crossing_keys,("AB","AC","BC"))
        self.assertTrue(result.attachments_preserved)
        self.assertTrue(result.exterior_preserved)

    def test_rejects_certificate_type_mismatch(self):
        result=audit_reidemeister_geometry("R2",r1())
        self.assertFalse(result.valid)
        self.assertIn("certificate type",result.errors[0])

    def test_invalid_native_certificate_stays_invalid(self):
        cert=r2()
        bad=R2DiskCertificate(
            cert.disk,cert.p_start,cert.p_end,cert.q_start,cert.q_end,
            cert.before_p,cert.before_q,cert.after_p,
            ((F(-2),F(-1)),(F(-1),F(1)),(F(2),F(1))),
            cert.exterior_before,cert.exterior_after,cert.over_strand)
        result=audit_reidemeister_geometry("R2",bad)
        self.assertFalse(result.valid)
        self.assertTrue(result.errors)


if __name__=="__main__":
    unittest.main()
