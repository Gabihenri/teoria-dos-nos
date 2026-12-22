import unittest
from fractions import Fraction as F
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate
from scripts.audit_join_ball_shared_simplex_intersections import audit_shared_simplex_intersections

class TestJoinBallSharedSimplexIntersections(unittest.TestCase):
    def certificate(self):
        source=(0,1,2,3,4,5); target=(0,11,12,13,14,5); circle=(20,21,22)
        comb=JoinBallMapCertificate(source,target,circle,target+circle)
        a=(F(-1,2),F(3,2),F(0)); b=(F(5,2),F(1),F(2))
        src=tuple(tuple(a[k]+F(i,5)*(b[k]-a[k]) for k in range(3)) for i in range(6))
        dst=(a,(F(0),F(2),F(1)),(F(2),F(0),F(1)),(F(0),F(0),F(0)),(F(2),F(2),F(-1)),b)
        circle_pts=((F(0),F(0),F(4)),(F(1),F(2),F(5)),(F(-2),F(1),F(6)))
        return JoinBallGeometricAnchorCertificate(comb,src,dst,circle_pts)

    def test_invalid_geometric_fixture_is_rejected_when_shared_intersections_exceed_simplexes(self):
        report=audit_shared_simplex_intersections(self.certificate())
        self.assertFalse(report.complete)
        self.assertTrue(any('intersection has an extreme point outside the shared simplex' in e for e in report.errors))

    def test_invalid_anchor_certificate_is_rejected(self):
        cert=self.certificate()
        bad=JoinBallGeometricAnchorCertificate(cert.combinatorial,cert.source_path_points,cert.target_path_points,((F(0),F(0),F(0)),)*3)
        report=audit_shared_simplex_intersections(bad)
        self.assertFalse(report.complete)

if __name__=='__main__': unittest.main()