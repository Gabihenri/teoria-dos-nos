import unittest

from scripts.verify_oriented_tangle_transcription import (
    Crossing, OrientedArc, OrientedTangle,
)
from scripts.verify_reidemeister_candidates import reidemeister_candidate_errors


def one_crossing():
    return OrientedTangle(
        "one-crossing",
        ("N", "E", "S", "W"),
        (Crossing("c1", ("a", "b", "c", "d"), ("a", "c"), 1),),
        (
            OrientedArc("n", ("port", "N"), ("crossing", "a")),
            OrientedArc("e", ("crossing", "b"), ("port", "E")),
            OrientedArc("s", ("crossing", "c"), ("port", "S")),
            OrientedArc("w", ("port", "W"), ("crossing", "d")),
        ),
    )


class TestReidemeisterCandidateFilter(unittest.TestCase):
    def test_r3_candidate_with_unchanged_diagram_passes_necessary_filter(self):
        tangle = one_crossing()
        self.assertEqual(reidemeister_candidate_errors("R3", tangle, tangle), [])

    def test_r1_rejects_crossing_count_change_of_two(self):
        tangle = one_crossing()
        errors = reidemeister_candidate_errors("R1", tangle, tangle)
        self.assertTrue(any("crossing-count change" in error for error in errors))

    def test_r2_rejects_crossing_count_change_of_one(self):
        tangle = one_crossing()
        extra = OrientedTangle(
            "two-crossings",
            tangle.boundary_order,
            (
                Crossing("c1", ("a", "b", "c", "d"), ("a", "c"), 1),
                Crossing("c2", ("e", "f", "g", "h"), ("e", "g"), -1),
            ),
            (
                OrientedArc("n_to_c1", ("port", "N"), ("crossing", "a")),
                OrientedArc("c1_to_c2", ("crossing", "c"), ("crossing", "e")),
                OrientedArc("c2_to_s", ("crossing", "g"), ("port", "S")),
                OrientedArc("w_to_c1", ("port", "W"), ("crossing", "d")),
                OrientedArc("c1_to_c2_other", ("crossing", "b"), ("crossing", "h")),
                OrientedArc("c2_to_e", ("crossing", "f"), ("port", "E")),
            ),
        )
        errors = reidemeister_candidate_errors("R2", tangle, extra)
        self.assertTrue(errors)
        self.assertTrue(any("crossing-count change" in error for error in errors), errors)

    def test_unknown_move_type_is_rejected(self):
        tangle = one_crossing()
        errors = reidemeister_candidate_errors("R4", tangle, tangle)
        self.assertTrue(any("unsupported" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
