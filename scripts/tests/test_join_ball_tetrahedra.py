import unittest
from fractions import Fraction as F
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate
from scripts.verify_join_ball_tetrahedra import audit_join_ball_tetrahedra

class TestJoinBallTetrahedra(unittest.TestCase):
    def certificate(self):
        source=(0,1,2,3,4,5)
        target=(0,11,12,13,14,5)
        circle=(20,21,22)
        comb=JoinBallMapCertificate(source,target,circle,target+circle)
        a=(F(-1,2),F(3,2),F(0)); b=(F(5,2),F(1),F(2))
        src=tuple(tuple(a[k]+F(i,5)*(b[k]-a[k]) for k in range(3)) for i in range(6))
        dst=(a,(F(0),F(2),F(1)),(F(2),F(0),F(1)),
             (F(0),F(0),F(0)),(F(2),F(2),F(-1)),b)
        circle_pts=((F(0),F(0),F(4)),(F(1),F(2),F(5)),(F(-2),F(1),F(6)))
        return JoinBallGeometricAnchorCertificate(comb,src,dst,circle_pts)

    def test_all_join_tetrahedra_have_nonzero_volume(self):
        report=audit_join_ball_tetrahedra(self.certificate())
        self.assertTrue(report.all_tetrahedra_nondegenerate,report.errors)
        self.assertEqual(report.source_tetrahedra_checked,15)
        self.assertEqual(report.target_tetrahedra_checked,15)

    def test_coplanar_circle_edge_rejects_degenerate_cells(self):
        cert=self.certificate()
        # All three circle vertices lie in z=0, and a path edge is also in z=0.
        flat=((F(0),F(0),F(0)),(F(1),F(0),F(0)),(F(0),F(1),F(0)))
        bad=JoinBallGeometricAnchorCertificate(cert.combinatorial,cert.source_path_points,
                                               cert.target_path_points,flat)
        report=audit_join_ball_tetrahedra(bad)
        self.assertFalse(report.all_tetrahedra_nondegenerate)

if __name__=="__main__":
    unittest.main()
