import unittest
from scripts.audit_join_ball_vertex_edge_links import audit_join_ball_vertex_edge_links

class TestJoinBallVertexEdgeLinks(unittest.TestCase):
    def test_all_vertex_and_edge_links_have_expected_ball_types(self):
        report=audit_join_ball_vertex_edge_links((0,1,2,3,4,5),(20,21,22))
        self.assertTrue(report.locally_manifold,report.errors)
        self.assertEqual((report.vertex_links_checked,report.vertex_sphere_links,report.vertex_disk_links),(9,4,5))
        self.assertEqual((report.edge_links_checked,report.edge_cycle_links,report.edge_path_links),(26,17,9))

    def test_repeated_path_vertex_is_rejected(self):
        report=audit_join_ball_vertex_edge_links((0,1,2,3,4,0),(20,21,22))
        self.assertFalse(report.locally_manifold)

    def test_overlapping_vertex_sets_are_rejected(self):
        report=audit_join_ball_vertex_edge_links((0,1,2,3,4,5),(20,21,0))
        self.assertFalse(report.locally_manifold)

if __name__=='__main__': unittest.main()