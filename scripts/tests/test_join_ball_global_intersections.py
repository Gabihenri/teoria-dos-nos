import unittest
from fractions import Fraction as F
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate
from scripts.audit_join_ball_global_intersections import audit_join_ball_global_intersections

class TestJoinBallGlobalIntersections(unittest.TestCase):
    def certificate(self):
        source=(0,1,2,3,4,5); target=(0,11,12,13,14,5); circle=(20,21,22)
        comb=JoinBallMapCertificate(source,target,circle,target+circle)
        a=(F(-1,2),F(3,2),F(0)); b=(F(5,2),F(1),F(2))
        src=tuple(tuple(a[k]+F(i,5)*(b[k]-a[k]) for k in range(3)) for i in range(6))
        dst=(a,(F(0),F(2),F(1)),(F(2),F(0),F(1)),
             (F(0),F(0),F(0)),(F(2),F(2),F(-1)),b)
        circle_pts=((F(0),F(0),F(4)),(F(1),F(2),F(5)),(F(-2),F(1),F(6)))
        return JoinBallGeometricAnchorCertificate(comb,src,dst,circle_pts)

    def test_global_audit_counts_all_pairs_and_keeps_unresolved(self):
        report=audit_join_ball_global_intersections(self.certificate())
        self.assertEqual(report.source_pairs_checked,105)
        self.assertEqual(report.target_pairs_checked,105)
        self.assertFalse(report.certified_global_geometric_complexes)
        self.assertGreater(report.source_inconclusive_pairs,0)
        self.assertGreater(report.target_inconclusive_pairs,0)

    def test_invalid_anchors_reject_global_audit(self):
        cert=self.certificate()
        bad=JoinBallGeometricAnchorCertificate(cert.combinatorial,cert.source_path_points[:-1],
                                                cert.target_path_points,cert.circle_points)
        report=audit_join_ball_global_intersections(bad)
        self.assertFalse(report.certified_global_geometric_complexes)
        self.assertEqual(report.source_pairs_checked,0)

if __name__=="__main__":
    unittest.main()
