import unittest

from scripts.verify_oriented_tangle_transcription import (
    Crossing, OrientedArc, OrientedTangle,
)
from scripts.verify_tangle_disk_planarity import validate_disk_planarity


def planar_star():
    return OrientedTangle(
        "planar-star",
        ("N", "E", "S", "W"),
        (Crossing("c1", ("a", "b", "c", "d"), ("a", "c"), 1),),
        (
            OrientedArc("n-a", ("port", "N"), ("crossing", "a")),
            OrientedArc("b-e", ("crossing", "b"), ("port", "E")),
            OrientedArc("s-c", ("port", "S"), ("crossing", "c")),
            OrientedArc("d-w", ("crossing", "d"), ("port", "W")),
        ),
    )


class TestTangleDiskPlanarity(unittest.TestCase):
    def test_accepts_planar_star_with_matching_boundary_order(self):
        self.assertEqual(validate_disk_planarity(planar_star()), [])

    def test_rejects_rotation_incompatible_with_fixed_boundary_order(self):
        t = planar_star()
        arcs = (
            OrientedArc("n-a", ("port", "N"), ("crossing", "a")),
            OrientedArc("c-e", ("crossing", "c"), ("port", "E")),
            OrientedArc("s-b", ("port", "S"), ("crossing", "b")),
            OrientedArc("d-w", ("crossing", "d"), ("port", "W")),
        )
        bad = OrientedTangle(t.tangle_id, t.boundary_order, t.crossings, arcs)
        errors = validate_disk_planarity(bad)
        self.assertTrue(any("genus" in error for error in errors), errors)

    def test_requires_valid_oriented_transcription_first(self):
        t = planar_star()
        bad = OrientedTangle(t.tangle_id, ("N", "E", "S", "N"), t.crossings, t.arcs)
        errors = validate_disk_planarity(bad)
        self.assertTrue(any("must pass validate_tangle" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
