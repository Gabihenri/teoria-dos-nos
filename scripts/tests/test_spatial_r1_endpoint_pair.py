import unittest
from fractions import Fraction as F
from scripts.audit_spatial_r1_endpoint_pair import SpatialArcPairCertificate,audit_spatial_arc_pair

class TestSpatialR1EndpointPair(unittest.TestCase):
    def pair(self):
        before=((F(-1,2),F(3,2),F(0)),(F(5,2),F(1),F(2)))
        after=(
            (F(-1,2),F(3,2),F(0)),
            (F(0),F(2),F(1)),
            (F(2),F(0),F(1)),
            (F(0),F(0),F(0)),
            (F(2),F(2),F(-1)),
            (F(5,2),F(1),F(2)),
        )
        return SpatialArcPairCertificate((before,),(after,))

    def test_both_spatial_arcs_are_embeddings_with_same_endpoints(self):
        report=audit_spatial_arc_pair(self.pair())
        self.assertTrue(report.certified_pair_of_embeddings,report.errors)
        self.assertTrue(report.endpoints_match)
        self.assertEqual(report.after_audit.certified_segment_pairs,6)

    def test_changed_endpoint_is_rejected(self):
        cert=self.pair()
        bad=cert.after[0][:-1]+((F(3),F(1),F(2)),)
        report=audit_spatial_arc_pair(SpatialArcPairCertificate(cert.before,(bad,)))
        self.assertFalse(report.certified_pair_of_embeddings)
        self.assertFalse(report.endpoints_match)

    def test_intersecting_after_arc_is_rejected(self):
        cert=self.pair()
        bad=((F(0),F(0),F(0)),(F(1),F(0),F(0)),
             (F(0),F(0),F(0)),(F(2),F(2),F(2)))
        report=audit_spatial_arc_pair(SpatialArcPairCertificate(cert.before,(bad,)))
        self.assertFalse(report.certified_pair_of_embeddings)

if __name__=="__main__":
    unittest.main()
