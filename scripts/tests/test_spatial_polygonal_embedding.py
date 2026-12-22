import unittest
from fractions import Fraction as F
from scripts.verify_spatial_polygonal_embedding import (
    SpatialPolygonalLink, spatial_embedding_errors,
)

class TestSpatialPolygonalEmbedding(unittest.TestCase):
    def test_skew_nonadjacent_segments_are_certified_disjoint(self):
        link = SpatialPolygonalLink(
            (((F(0),F(0),F(0)),(F(1),F(0),F(0))),
             ((F(0),F(1),F(1)),(F(0),F(2),F(1)))),
            (False,False),
        )
        report = spatial_embedding_errors(link)
        self.assertTrue(report.certified_embedding, report.errors)
        self.assertEqual(report.certified_segment_pairs, 1)

    def test_coplanar_disjoint_segments_are_conservatively_inconclusive(self):
        link = SpatialPolygonalLink(
            (((F(0),F(0),F(0)),(F(1),F(0),F(0))),
             ((F(0),F(1),F(0)),(F(1),F(1),F(0)))),
            (False,False),
        )
        report = spatial_embedding_errors(link)
        self.assertFalse(report.certified_embedding)
        self.assertEqual(report.inconclusive_segment_pairs, 1)

    def test_forbidden_shared_vertex_is_rejected(self):
        link = SpatialPolygonalLink(
            (((F(0),F(0),F(0)),(F(1),F(0),F(0))),
             ((F(1),F(0),F(0)),(F(1),F(1),F(1)))),
            (False,False),
        )
        report = spatial_embedding_errors(link)
        self.assertFalse(report.certified_embedding)
        self.assertTrue(any("forbidden vertex" in e for e in report.errors))

    def test_zero_length_segment_is_rejected(self):
        link = SpatialPolygonalLink(
            (((F(0),F(0),F(0)),(F(0),F(0),F(0))),),
            (False,),
        )
        report = spatial_embedding_errors(link)
        self.assertFalse(report.certified_embedding)
        self.assertTrue(any("zero-length" in e for e in report.errors))

    def test_adjacent_backtrack_is_rejected(self):
        link = SpatialPolygonalLink(
            (((F(0),F(0),F(0)),(F(1),F(0),F(0)),(F(0),F(0),F(0))),),
            (False,),
        )
        report = spatial_embedding_errors(link)
        self.assertFalse(report.certified_embedding)
        self.assertTrue(any("backtrack" in e for e in report.errors))

if __name__ == "__main__":
    unittest.main()
