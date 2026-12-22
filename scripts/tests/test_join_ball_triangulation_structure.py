import unittest
from scripts.audit_join_ball_triangulation_structure import audit_join_ball_triangulation_structure

class TestJoinBallTriangulationStructure(unittest.TestCase):
    def test_expected_join_has_15_tets_33_facets_6_boundary_27_internal(self):
        report=audit_join_ball_triangulation_structure((0,1,2,3,4,5),(20,21,22))
        self.assertTrue(report.structurally_valid,report.errors)
        self.assertEqual((report.tetrahedra,report.distinct_triangular_facets,report.boundary_facets,report.internal_facets),(15,33,6,27))

    def test_repeated_path_vertex_is_rejected(self):
        report=audit_join_ball_triangulation_structure((0,1,2,3,4,0),(20,21,22))
        self.assertFalse(report.structurally_valid)

    def test_overlapping_path_and_circle_vertices_are_rejected(self):
        report=audit_join_ball_triangulation_structure((0,1,2,3,4,5),(20,21,0))
        self.assertFalse(report.structurally_valid)

if __name__=='__main__': unittest.main()