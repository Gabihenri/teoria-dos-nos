import unittest
from itertools import permutations

from scripts.verify_oriented_tangle_transcription import (
    Crossing, OrientedArc, OrientedTangle,
)
from scripts.verify_tangle_disk_planarity import validate_disk_planarity
from scripts.verify_oriented_tangle_transcription import ribbon_surface_invariants
from scripts.tests.test_oriented_tangle_transcription import with_k5_ribbon_component


def planar_star():
    return OrientedTangle(
        "planar-star",
        ("N", "E", "S", "W"),
        (Crossing("c1", ("a", "b", "c", "d"), ("a", "c"), 1),),
        (
            OrientedArc("n-a", ("port", "N"), ("crossing", "a")),
            OrientedArc("e-b", ("port", "E"), ("crossing", "b")),
            OrientedArc("c-s", ("crossing", "c"), ("port", "S")),
            OrientedArc("d-w", ("crossing", "d"), ("port", "W")),
        ),
    )


def planar_tangle_with_closed_component():
    base = planar_star()
    crossings = base.crossings + (
        Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), 1),
        Crossing("c3", ("i", "l", "k", "j"), ("i", "k"), -1),
    )
    arcs = base.arcs + (
        OrientedArc("e-i", ("crossing", "e"), ("crossing", "i")),
        OrientedArc("j-f", ("crossing", "j"), ("crossing", "f")),
        OrientedArc("k-g", ("crossing", "k"), ("crossing", "g")),
        OrientedArc("h-l", ("crossing", "h"), ("crossing", "l")),
    )
    return OrientedTangle("planar-with-closed-component",
                          base.boundary_order, crossings, arcs)


class TestTangleDiskPlanarity(unittest.TestCase):
    def test_accepts_planar_star_with_matching_boundary_order(self):
        tangle = planar_star()
        self.assertEqual(validate_disk_planarity(tangle), [])
        self.assertEqual(ribbon_surface_invariants(tangle)["genus"], 0)

    def test_accepts_disconnected_planar_closed_component(self):
        tangle = planar_tangle_with_closed_component()
        self.assertEqual(ribbon_surface_invariants(tangle)["genus"], 0)
        self.assertEqual(validate_disk_planarity(tangle), [])

    def test_rejects_positive_genus_ribbon_component(self):
        tangle = with_k5_ribbon_component()
        self.assertEqual(ribbon_surface_invariants(tangle)["genus"], 2)
        errors = validate_disk_planarity(tangle)
        self.assertTrue(any("genus 2" in error for error in errors), errors)

    def test_exhaustive_four_port_assignments_match_cyclic_order(self):
        ports = ("N", "E", "S", "W")
        halfedges = ("a", "b", "c", "d")
        accepted = []
        for assignment in permutations(halfedges):
            arcs = tuple(
                OrientedArc(
                    f"{port}-{halfedge}",
                    ("port", port) if halfedge in ("a", "b") else ("crossing", halfedge),
                    ("crossing", halfedge) if halfedge in ("a", "b") else ("port", port),
                )
                for port, halfedge in zip(ports, assignment)
            )
            tangle = OrientedTangle(
                "four-port-permutation",
                ports,
                (Crossing("c1", halfedges, ("a", "c"), 1),),
                arcs,
            )
            if validate_disk_planarity(tangle) == []:
                accepted.append(assignment)

        # The four cyclic shifts preserve the oriented rotation; the other
        # twenty assignments change the cyclic order relative to the disk.
        expected = {
            halfedges[i:] + halfedges[:i] for i in range(4)
        }
        self.assertEqual(set(accepted), expected)
        self.assertEqual(len(accepted), 4)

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


    def test_rejects_mirrored_crossing_rotation_with_fixed_boundary_orientation(self):
        t = planar_star()
        mirrored = Crossing(
            "c1", ("a", "d", "c", "b"), ("a", "c"), 1
        )
        bad = OrientedTangle(t.tangle_id, t.boundary_order, (mirrored,), t.arcs)
        errors = validate_disk_planarity(bad)
        self.assertTrue(any("genus" in error for error in errors), errors)

    def test_accepts_global_mirror_when_boundary_order_is_reversed_too(self):
        t = planar_star()
        mirrored = Crossing(
            "c1", ("a", "d", "c", "b"), ("a", "c"), 1
        )
        reversed_boundary = tuple(reversed(t.boundary_order))
        mirrored_tangle = OrientedTangle(
            t.tangle_id, reversed_boundary, (mirrored,), t.arcs
        )
        self.assertEqual(validate_disk_planarity(mirrored_tangle), [])

    def test_requires_valid_oriented_transcription_first(self):
        t = planar_star()
        bad = OrientedTangle(t.tangle_id, ("N", "E", "S", "N"), t.crossings, t.arcs)
        errors = validate_disk_planarity(bad)
        self.assertTrue(any("must pass validate_tangle" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
