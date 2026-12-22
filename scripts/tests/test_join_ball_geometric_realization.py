import unittest
from fractions import Fraction as F
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate
from scripts.audit_join_ball_geometric_realization import audit_join_ball_geometric_realization

class TestJoinBallGeometricRealization(unittest.TestCase):
    def certificate(self):
        source=(0,1,2,3,4,5); target=(0,11,12,13,14,5); circle=(20,21,22)
        comb=JoinBallMapCertificate(source,target,circle,target+circle)
        a=(F(0),F(0),F(-1)); b=(F(0),F(0),F(1))
        src=tuple(tuple(a[k]+F(i,5)*(b[k]-a[k]) for k in range(3)) for i in range(6))
        dst=(a,(F(1,4),F(0),F(-1,2)),(F(0),F(1,4),F(0)),(F(-1,4),F(0),F(1,2)),(F(0),F(-1,4),F(3,4)),b)
        circle_pts=((F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(-1),F(-1),F(0)))
        return JoinBallGeometricAnchorCertificate(comb,src,dst,circle_pts)

    def test_aggregate_reports_each_independent_obligation(self):
        report=audit_join_ball_geometric_realization(self.certificate())
        self.assertTrue(report.anchor_compatibility)
        self.assertTrue(report.tetrahedra_nondegenerate)
        self.assertIsInstance(report.all_pair_intersections_certified,bool)
        self.assertIsInstance(report.global_orientation_coherent,bool)
        self.assertIsInstance(report.boundary_geometrically_embedded,bool)
        self.assertTrue(report.separation_witnesses_complete)
        self.assertIsInstance(report.shared_simplex_intersections_complete,bool)
        self.assertEqual(report.pair_summary['source'].total,105)
        self.assertEqual(report.pair_summary['target'].total,105)

    def test_unresolved_pairs_prevent_embedded_ball_claim(self):
        report=audit_join_ball_geometric_realization(self.certificate())
        self.assertFalse(report.all_pair_intersections_certified)
        self.assertFalse(report.certified_embedded_3ball)


    def test_degenerate_tetrahedra_errors_are_preserved_in_aggregate(self):
        cert=self.certificate()
        collinear=((F(1),F(0),F(0)),(F(2),F(0),F(0)),(F(3),F(0),F(0)))
        bad=JoinBallGeometricAnchorCertificate(cert.combinatorial,cert.source_path_points,cert.target_path_points,collinear)
        report=audit_join_ball_geometric_realization(bad)
        self.assertFalse(report.tetrahedra_nondegenerate)
        self.assertTrue(any("degenerate tetrahedron" in e for e in report.errors))
        self.assertFalse(report.certified_embedded_3ball)

if __name__=='__main__': unittest.main()