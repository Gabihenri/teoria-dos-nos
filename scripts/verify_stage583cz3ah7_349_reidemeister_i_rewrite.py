#!/usr/bin/env python3
"""AH.7.349: explicit Reidemeister-I rewrite on a canonical plane-map patch.

The rewrite is intentionally narrow: it certifies one isolated kink patch
and its inverse, not arbitrary diagram-wide R1 recognition.
"""
from verify_stage583cz3ah7_348_plane_diagram_schema import validate_plane_diagram


def zero_crossing_circle():
    return {
        "edge_pairs": [(0, 1)],
        "vertex_rotations": {0: [0, 1]},
        "crossings": {},
        "over_strands": {},
    }


def one_crossing_kink():
    return {
        "edge_pairs": [(0, 1), (2, 3)],
        "vertex_rotations": {0: [0, 1, 2, 3]},
        "crossings": {0: [(0, 2), (1, 3)]},
        "over_strands": {0: (0, 2)},
    }


def _validate(diagram):
    return validate_plane_diagram(**diagram)


def add_r1_kink(diagram):
    """Apply the canonical R1 insertion to the zero-crossing circle patch."""
    if diagram != zero_crossing_circle():
        raise ValueError("R1 insertion expects the canonical zero-crossing circle patch")
    result = one_crossing_kink()
    _validate(result)
    return result


def remove_r1_kink(diagram):
    """Apply the inverse R1 rewrite to the canonical one-crossing kink patch."""
    if diagram != one_crossing_kink():
        raise ValueError("R1 removal expects the canonical isolated one-crossing kink patch")
    result = zero_crossing_circle()
    _validate(result)
    return result


def verify():
    plain = zero_crossing_circle()
    kinked = add_r1_kink(plain)
    plain_stats = _validate(plain)
    kink_stats = _validate(kinked)
    restored = remove_r1_kink(kinked)
    assert restored == plain
    assert plain_stats["projection_components"] == kink_stats["projection_components"] == 1
    assert plain_stats["strand_components"] == kink_stats["strand_components"] == 1
    assert plain_stats["euler_characteristic"] == kink_stats["euler_characteristic"] == 2
    assert plain_stats["crossings"] == 0
    assert kink_stats["crossings"] == 1
    return {
        "plain": plain_stats,
        "after_r1": kink_stats,
        "inverse_restores_exact_input": restored == plain,
        "preserved": ["one projection component", "one closed strand component",
                      "sphere Euler characteristic"],
        "changed": {"crossing_count": [0, 1]},
        "scope": (
            "Exact canonical R1 patch rewrite only. Not a general local move "
            "recognizer, not R2/R3, and not a proof that arbitrary diagrams "
            "are equivalent."
        ),
    }


if __name__ == "__main__":
    print(verify())
