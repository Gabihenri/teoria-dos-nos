#!/usr/bin/env python3
"""AH.7.350: detect local Reidemeister-I monogon candidates in plane maps.

A candidate is deliberately only a combinatorial local pattern: an edge
whose two darts are incident to the same 4-valent crossing and consecutive
in that vertex's cyclic rotation. Detection is not an isotopy proof and does
not perform the reduction.
"""
from verify_stage583cz3ah7_348_plane_diagram_schema import validate_plane_diagram


def find_r1_monogon_candidates(diagram):
    """Return sorted (crossing_vertex, edge_pair) monogon candidates."""
    validate_plane_diagram(**diagram)

    dart_vertex = {
        dart: vertex
        for vertex, rotation in diagram["vertex_rotations"].items()
        for dart in rotation
    }
    candidates = []
    for edge in diagram["edge_pairs"]:
        a, b = edge
        vertex = dart_vertex[a]
        if dart_vertex[b] != vertex or vertex not in diagram["crossings"]:
            continue

        rotation = diagram["vertex_rotations"][vertex]
        positions = {dart: i for i, dart in enumerate(rotation)}
        distance = (positions[a] - positions[b]) % len(rotation)
        if distance in (1, len(rotation) - 1):
            candidates.append((vertex, tuple(sorted(edge))))

    return sorted(candidates)


def verify():
    from verify_stage583cz3ah7_349_reidemeister_i_rewrite import one_crossing_kink

    kink = one_crossing_kink()
    candidates = find_r1_monogon_candidates(kink)
    assert candidates == [(0, (0, 1)), (0, (2, 3))]

    # A nontrivial connected planar map: only (1,2) is a loop at the
    # crossing; the other two edges connect it to a 2-valent vertex.
    mixed = {
        "edge_pairs": [(0, 4), (1, 2), (3, 5)],
        "vertex_rotations": {0: [0, 1, 2, 3], 1: [4, 5]},
        "crossings": {0: [(0, 2), (1, 3)]},
        "over_strands": {0: (0, 2)},
    }
    assert find_r1_monogon_candidates(mixed) == [(0, (1, 2))]

    return {
        "canonical_kink_candidates": [list(item) for item in candidates],
        "mixed_map_candidates": [list(item) for item in find_r1_monogon_candidates(mixed)],
        "criterion": "edge loop at a 4-valent crossing with consecutive darts in its cyclic rotation",
        "scope": "Candidate detection only; no arbitrary R1 reduction, R2/R3, or isotopy certification.",
    }


if __name__ == "__main__":
    print(verify())
