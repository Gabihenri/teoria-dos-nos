import unittest
from fractions import Fraction as F
from scripts.verify_reidemeister_r1_geometry import R1DiskCertificate
from scripts.verify_r1_spatial_lift import R1SpatialLiftCertificate
from scripts.verify_r1_spatial_embedding import audit_r1_spatial_embedding

class TestR1SpatialEmbedding(unittest.TestCase):
    def certificate(self, heights=(F(0),F(1),F(1),F(0),F(-1),F(2))):
        d=R1DiskCertificate(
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
        return R1SpatialLiftCertificate(d,(F(0),F(0)),heights)

    def test_generic_rational_lift_is_full_spatial_embedding(self):
        report=audit_r1_spatial_embedding(self.certificate())
        self.assertTrue(report.certified_spatial_embedding,report.errors)
        self.assertEqual(report.embedding_audit.certified_segment_pairs,6)
        self.assertEqual(report.embedding_audit.inconclusive_segment_pairs,0)

    def test_degenerate_heights_are_not_certified(self):
        report=audit_r1_spatial_embedding(self.certificate((F(0),)*6))
        self.assertFalse(report.certified_spatial_embedding)
        self.assertFalse(report.crossing_lift_valid)

if __name__=="__main__":
    unittest.main()
