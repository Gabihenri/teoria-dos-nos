import unittest
from fractions import Fraction as F
from scripts.audit_tetrahedron_exact_barycentric_intersection import exact_tetrahedron_intersection, exact_intersection_extreme_points, exact_point_in_simplex

class TestExactBarycentricIntersection(unittest.TestCase):
    def test_disjoint_parallel_tetrahedra(self):
        a=((F(0),F(0),F(0)),(F(0),F(1),F(0)),(F(0),F(0),F(1)),(F(0),F(1),F(1)))
        b=((F(3),F(0),F(0)),(F(3),F(1),F(0)),(F(3),F(0),F(1)),(F(3),F(1),F(1)))
        r=exact_tetrahedron_intersection(a,b)
        self.assertFalse(r.intersects)
        self.assertIsNone(r.witness)

    def test_overlapping_tetrahedra_return_exact_witness(self):
        a=((F(0),F(0),F(0)),(F(2),F(0),F(0)),(F(0),F(2),F(0)),(F(0),F(0),F(2)))
        b=((F(1),F(0),F(0)),(F(3),F(0),F(0)),(F(1),F(2),F(0)),(F(1),F(0),F(2)))
        r=exact_tetrahedron_intersection(a,b)
        self.assertTrue(r.intersects)
        self.assertIsNotNone(r.witness)
        self.assertEqual(sum(r.left_weights),F(1))
        self.assertEqual(sum(r.right_weights),F(1))
        self.assertTrue(all(x>=0 for x in r.left_weights+r.right_weights))

    def test_touching_at_one_point_is_intersection(self):
        a=((F(0),F(0),F(0)),(F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(0),F(0),F(1)))
        b=((F(0),F(0),F(0)),(F(-1),F(0),F(0)),(F(0),F(-1),F(0)),(F(0),F(0),F(-1)))
        r=exact_tetrahedron_intersection(a,b)
        self.assertTrue(r.intersects)
        self.assertEqual(r.witness,(F(0),F(0),F(0)))


    def test_intersection_extreme_points_for_shared_vertex(self):
        a=((F(0),F(0),F(0)),(F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(0),F(0),F(1)))
        b=((F(0),F(0),F(0)),(F(-1),F(0),F(0)),(F(0),F(-1),F(0)),(F(0),F(0),F(-1)))
        pts=exact_intersection_extreme_points(a,b)
        self.assertEqual(pts,((F(0),F(0),F(0)),))
        self.assertIsNotNone(exact_point_in_simplex(pts[0],[a[0]]))

    def test_point_outside_shared_simplex_is_rejected(self):
        point=(F(1,2),F(1,2),F(0))
        edge=[(F(0),F(0),F(0)),(F(1),F(0),F(0))]
        self.assertIsNone(exact_point_in_simplex(point,edge))

if __name__=='__main__': unittest.main()