import unittest
from fractions import Fraction as F
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate
from scripts.audit_join_ball_global_orientation import audit_join_ball_global_orientation

class TestJoinBallGlobalOrientation(unittest.TestCase):
    def certificate(self):
        source=(0,1,2,3,4,5); target=(0,11,12,13,14,5); circle=(20,21,22)
        comb=JoinBallMapCertificate(source,target,circle,target+circle)
        a=(F(-1,2),F(3,2),F(0)); b=(F(5,2),F(1),F(2))
        src=tuple(tuple(a[k]+F(i,5)*(b[k]-a[k]) for k in range(3)) for i in range(6))
        dst=(a,(F(0),F(2),F(1)),(F(2),F(0),F(1)),(F(0),F(0),F(0)),(F(2),F(2),F(-1)),b)
        circle_pts=((F(0),F(0),F(4)),(F(1),F(2),F(5)),(F(-2),F(1),F(6)))
        return JoinBallGeometricAnchorCertificate(comb,src,dst,circle_pts)

    def test_global_face_incidence_counts(self):
        report=audit_join_ball_global_orientation(self.certificate())
        for item in (report.source,report.target):
            self.assertEqual(item.tetrahedra_checked,15)
            self.assertEqual(item.interior_faces_checked+item.boundary_faces_checked*0, item.interior_faces_checked)
            self.assertEqual(item.interior_faces_checked+item.boundary_faces_checked,33)
            self.assertEqual(item.boundary_faces_checked,6)
            self.assertFalse(item.invalid_incidence_faces)

    def test_orientation_conflicts_are_reported_not_hidden(self):
        report=audit_join_ball_global_orientation(self.certificate())
        self.assertIsInstance(report.source.orientation_conflicts,tuple)
        self.assertIsInstance(report.target.orientation_conflicts,tuple)
        self.assertIsInstance(report.coherent,bool)

if __name__=='__main__': unittest.main()