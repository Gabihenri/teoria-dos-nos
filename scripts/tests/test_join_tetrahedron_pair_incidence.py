import unittest
from fractions import Fraction as F
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate
from scripts.audit_join_tetrahedron_pair_incidence import audit_join_tetrahedron_pairs

class TestJoinTetrahedronPairIncidence(unittest.TestCase):
    def certificate(self):
        source=(0,1,2,3,4,5); target=(0,11,12,13,14,5); circle=(20,21,22)
        comb=JoinBallMapCertificate(source,target,circle,target+circle)
        a=(F(-1,2),F(3,2),F(0)); b=(F(5,2),F(1),F(2))
        src=tuple(tuple(a[k]+F(i,5)*(b[k]-a[k]) for k in range(3)) for i in range(6))
        dst=(a,(F(0),F(2),F(1)),(F(2),F(0),F(1)),
             (F(0),F(0),F(0)),(F(2),F(2),F(-1)),b)
        circle_pts=((F(0),F(0),F(4)),(F(1),F(2),F(5)),(F(-2),F(1),F(6)))
        return JoinBallGeometricAnchorCertificate(comb,src,dst,circle_pts)

    def test_pair_audit_reports_shared_faces_and_unresolved_pairs(self):
        report=audit_join_tetrahedron_pairs(self.certificate())
        self.assertEqual(report.pairs_checked,210)
        self.assertGreater(report.shared_face_pairs,0)
        self.assertGreater(report.inconclusive_pairs,0)
        self.assertFalse(report.all_pair_intersections_certified)

    def test_invalid_anchor_certificate_is_rejected(self):
        cert=self.certificate()
        bad=JoinBallGeometricAnchorCertificate(cert.combinatorial,cert.source_path_points[:-1],
                                                cert.target_path_points,cert.circle_points)
        report=audit_join_tetrahedron_pairs(bad)
        self.assertFalse(report.all_pair_intersections_certified)
        self.assertEqual(report.pairs_checked,0)

if __name__=="__main__":
    unittest.main()
