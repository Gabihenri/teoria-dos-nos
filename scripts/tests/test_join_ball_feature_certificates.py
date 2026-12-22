import unittest
from fractions import Fraction as F
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate
from scripts.audit_join_ball_feature_certificates import audit_join_ball_feature_certificates

class TestJoinBallFeatureCertificates(unittest.TestCase):
    def test_collects_source_and_target_exact_normals(self):
        source=(0,1,2,3,4,5); target=(0,11,12,13,14,5); circle=(20,21,22)
        comb=JoinBallMapCertificate(source,target,circle,target+circle)
        a=(F(-1,2),F(3,2),F(0)); b=(F(5,2),F(1),F(2))
        src=tuple(tuple(a[k]+F(i,5)*(b[k]-a[k]) for k in range(3)) for i in range(6))
        dst=(a,(F(0),F(2),F(1)),(F(2),F(0),F(1)),(F(0),F(0),F(0)),(F(2),F(2),F(-1)),b)
        circle_pts=((F(0),F(0),F(4)),(F(1),F(2),F(5)),(F(-2),F(1),F(6)))
        cert=JoinBallGeometricAnchorCertificate(comb,src,dst,circle_pts)
        report=audit_join_ball_feature_certificates(cert)
        self.assertTrue(report.certificates_valid,report.errors)
        self.assertGreater(len(report.source_certificates),0)
        self.assertGreater(len(report.target_certificates),0)
        for item in report.source_certificates+report.target_certificates:
            self.assertEqual(len(item.normal),3)
            self.assertTrue(all(isinstance(x,F) for x in item.normal))

if __name__=='__main__': unittest.main()