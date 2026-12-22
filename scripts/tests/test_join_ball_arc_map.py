import unittest
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate,audit_join_ball_map

class TestJoinBallArcMap(unittest.TestCase):
    def certificate(self):
        # Source path is a six-vertex subdivision of a straight arc;
        # target path is an abstract six-vertex polygonal arc.
        source=(0,1,2,3,4,5)
        target=(0,11,12,13,14,5)
        circle=(20,21,22)
        mapping=target+circle
        return JoinBallMapCertificate(source,target,circle,mapping)

    def test_join_ball_map_carries_path_and_fixes_boundary(self):
        report=audit_join_ball_map(self.certificate())
        self.assertTrue(report.certified_combinatorial_pl_homeomorphism,report.errors)
        self.assertEqual(report.tetrahedra_checked,15)
        self.assertEqual(report.boundary_vertices_fixed,5)
        self.assertEqual(report.path_edges_checked,5)
        self.assertEqual(report.boundary_triangles_checked,6)
        self.assertEqual(report.interior_triangles_checked,27)

    def test_wrong_path_order_is_rejected(self):
        cert=self.certificate()
        bad=JoinBallMapCertificate(cert.source_path,cert.target_path,cert.circle_vertices,
                                   (10,12,11,13,14,15,20,21,22))
        report=audit_join_ball_map(bad)
        self.assertFalse(report.certified_combinatorial_pl_homeomorphism)

    def test_nonfixed_circle_vertex_is_rejected(self):
        cert=self.certificate()
        bad=JoinBallMapCertificate(cert.source_path,cert.target_path,cert.circle_vertices,
                                   cert.target_path+(21,20,22))
        report=audit_join_ball_map(bad)
        self.assertFalse(report.certified_combinatorial_pl_homeomorphism)

    def test_unequal_path_subdivisions_are_rejected(self):
        cert=self.certificate()
        bad=JoinBallMapCertificate((0,1,2),cert.target_path,cert.circle_vertices,
                                   (10,11,12,13,14,15,20,21,22))
        report=audit_join_ball_map(bad)
        self.assertFalse(report.certified_combinatorial_pl_homeomorphism)

if __name__=="__main__":
    unittest.main()
