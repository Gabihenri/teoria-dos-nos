import unittest
from fractions import Fraction as F
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate
from scripts.audit_join_ball_boundary_geometry import audit_join_ball_boundary_geometry

class TestJoinBallBoundaryGeometry(unittest.TestCase):
    def certificate(self):
        source=(0,1,2,3,4,5); target=(0,11,12,13,14,5); circle=(20,21,22)
        comb=JoinBallMapCertificate(source,target,circle,target+circle)
        a=(F(0),F(0),F(-1)); b=(F(0),F(0),F(1))
        src=tuple(tuple(a[k]+F(i,5)*(b[k]-a[k]) for k in range(3)) for i in range(6))
        dst=(a,(F(1,4),F(0),F(-1,2)),(F(0),F(1,4),F(0)),(F(-1,4),F(0),F(1,2)),(F(0),F(-1,4),F(3,4)),b)
        circle_pts=((F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(-1),F(-1),F(0)))
        return JoinBallGeometricAnchorCertificate(comb,src,dst,circle_pts)

    def test_both_boundary_surfaces_are_geometrically_embedded(self):
        report=audit_join_ball_boundary_geometry(self.certificate())
        self.assertTrue(report.both_boundaries_embedded,report)
        self.assertEqual(report.source.triangles_checked,6)
        self.assertEqual(report.target.triangles_checked,6)

    def test_degenerate_boundary_triangle_is_rejected(self):
        cert=self.certificate()
        flat=((F(0),F(0),F(-1)),(F(1),F(0),F(0)),(F(2),F(0),F(0)))
        bad=JoinBallGeometricAnchorCertificate(cert.combinatorial,cert.source_path_points,cert.target_path_points,flat)
        report=audit_join_ball_boundary_geometry(bad)
        self.assertFalse(report.both_boundaries_embedded)
        self.assertTrue(report.source.degenerate_triangles)

if __name__=='__main__': unittest.main()