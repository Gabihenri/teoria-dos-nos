import unittest
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate
from scripts.audit_join_ball_boundary_surface import audit_join_ball_boundary_surface

class TestJoinBallBoundarySurface(unittest.TestCase):
    def certificate(self):
        source=(0,1,2,3,4,5); target=(0,11,12,13,14,5); circle=(20,21,22)
        return JoinBallMapCertificate(source,target,circle,target+circle)

    def test_boundary_is_closed_connected_combinatorial_sphere(self):
        report=audit_join_ball_boundary_surface(self.certificate())
        self.assertTrue(report.both_satisfy_combinatorial_sphere_conditions)
        for surface in (report.source,report.target):
            self.assertEqual(len(surface.vertices),5)
            self.assertEqual(len(surface.edges),9)
            self.assertEqual(len(surface.triangles),6)
            self.assertEqual(surface.euler_characteristic,2)
            self.assertEqual(len(surface.disconnected_components),1)
            self.assertFalse(surface.edge_incidence_errors)
            self.assertFalse(surface.bad_vertex_links)

    def test_invalid_combinatorial_join_is_rejected(self):
        bad=JoinBallMapCertificate((0,1,1),(0,2,3),(4,5,6),(0,2,3,4,5,6))
        report=audit_join_ball_boundary_surface(bad)
        self.assertTrue(report.errors)

if __name__=='__main__': unittest.main()