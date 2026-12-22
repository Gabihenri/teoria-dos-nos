import unittest
from fractions import Fraction as F
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate
from scripts.verify_join_ball_geometric_anchors import (
    JoinBallGeometricAnchorCertificate, audit_join_ball_geometric_anchors,
)

class TestJoinBallGeometricAnchors(unittest.TestCase):
    def certificate(self):
        source=(0,1,2,3,4,5)
        target=(0,11,12,13,14,5)
        circle=(20,21,22)
        combinatorial=JoinBallMapCertificate(source,target,circle,target+circle)
        a=(F(-1,2),F(3,2),F(0))
        b=(F(5,2),F(1),F(2))
        source_points=tuple(tuple(a[k]+F(i,5)*(b[k]-a[k]) for k in range(3)) for i in range(6))
        target_points=(
            a,
            (F(0),F(2),F(1)),
            (F(2),F(0),F(1)),
            (F(0),F(0),F(0)),
            (F(2),F(2),F(-1)),
            b,
        )
        circle_points=((F(0),F(0),F(4)),(F(1),F(0),F(4)),(F(0),F(1),F(4)))
        return JoinBallGeometricAnchorCertificate(combinatorial,source_points,target_points,circle_points)

    def test_exact_path_anchors_and_endpoints(self):
        report=audit_join_ball_geometric_anchors(self.certificate())
        self.assertTrue(report.certified_anchor_compatibility,report.errors)
        self.assertEqual(report.source_vertices_checked,6)
        self.assertEqual(report.target_vertices_checked,6)
        self.assertEqual(report.fixed_circle_vertices_checked,3)

    def test_mismatched_marked_endpoint_is_rejected(self):
        cert=self.certificate()
        points=list(cert.target_path_points)
        points[0]=(F(9),F(9),F(9))
        bad=JoinBallGeometricAnchorCertificate(cert.combinatorial,cert.source_path_points,tuple(points),cert.circle_points)
        self.assertFalse(audit_join_ball_geometric_anchors(bad).certified_anchor_compatibility)

    def test_nonrational_coordinate_is_rejected(self):
        cert=self.certificate()
        points=list(cert.target_path_points)
        points[2]=(2.0,F(0),F(1))
        bad=JoinBallGeometricAnchorCertificate(cert.combinatorial,cert.source_path_points,tuple(points),cert.circle_points)
        self.assertFalse(audit_join_ball_geometric_anchors(bad).certified_anchor_compatibility)

if __name__=="__main__":
    unittest.main()
