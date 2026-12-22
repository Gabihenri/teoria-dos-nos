import unittest
from fractions import Fraction as F
from scripts.verify_reidemeister_r1_geometry import R1DiskCertificate
from scripts.verify_r1_spatial_lift import R1SpatialLiftCertificate,audit_r1_spatial_lift

class TestR1SpatialLift(unittest.TestCase):
    def diagram(self):
        return R1DiskCertificate(
            (F(-1,2),F(-1,2),F(5,2),F(5,2)),
            (F(-1,2),F(3,2)),(F(5,2),F(1)),
            ((F(-1,2),F(3,2)),(F(5,2),F(1))),
            ((F(-1,2),F(3,2)),(F(0),F(2)),(F(2),F(0)),
             (F(0),F(0)),(F(2),F(2)),(F(5,2),F(1))),
            (((F(-2),F(0)),(F(-1,2),F(3,2))),
             ((F(5,2),F(1)),(F(3),F(0)))),
            (((F(-2),F(0)),(F(-1,2),F(3,2))),
             ((F(5,2),F(1)),(F(3),F(0)))),
            1
        )

    def test_over_branch_is_strictly_above_under_branch(self):
        d=self.diagram()
        cert=R1SpatialLiftCertificate(d,(F(0),F(0)),(F(0),F(1),F(1),F(0),F(0),F(0)))
        report=audit_r1_spatial_lift(cert)
        self.assertTrue(report.certified_crossing_lift,report.errors)
        self.assertEqual(report.crossing_point,(F(1),F(1)))
        self.assertGreater(report.over_height,report.under_height)

    def test_equal_heights_do_not_resolve_projected_crossing(self):
        d=self.diagram()
        cert=R1SpatialLiftCertificate(d,(F(0),F(0)),(F(0),F(0),F(0),F(0),F(0),F(0)))
        report=audit_r1_spatial_lift(cert)
        self.assertFalse(report.certified_crossing_lift)
        self.assertTrue(any("strictly greater height" in e for e in report.errors))

    def test_wrong_height_order_is_rejected(self):
        d=self.diagram()
        cert=R1SpatialLiftCertificate(d,(F(0),F(0)),(F(0),F(0),F(0),F(1),F(1),F(0)))
        report=audit_r1_spatial_lift(cert)
        self.assertFalse(report.certified_crossing_lift)

if __name__=="__main__":
    unittest.main()
