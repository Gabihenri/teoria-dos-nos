#!/usr/bin/env python3
"""AH.7.343: rigidity of the seven-label configuration in the 3-cube."""
from itertools import combinations, product


def label_for(vertex, blockers):
    return sum(
        1 << coordinate
        for coordinate, blocker in enumerate(blockers)
        if vertex & blocker == 0
    )


def cube_edges(vertices):
    return tuple(sorted(
        (a, b) for a, b in combinations(vertices, 2)
        if (a ^ b).bit_count() == 1
    ))


def classify():
    records = []
    solutions = []
    for missing in range(8):
        vertices = tuple(v for v in range(8) if v != missing)
        for blockers in product(range(1, 8), repeat=3):
            labels = tuple(label_for(v, blockers) for v in vertices)
            record = {
                "missing_vertex": missing,
                "blockers": blockers,
                "labels": labels,
                "distinct_labels": len(set(labels)),
                "all_nonempty": 0 not in labels,
            }
            records.append(record)
            if record["distinct_labels"] == 7 and record["all_nonempty"]:
                solutions.append(record)
    return records, solutions


def verify():
    records, solutions = classify()
    assert len(records) == 8 * (7 ** 3) == 2744
    assert len(solutions) == 6

    # Seven-label solutions are exactly permutations of the three singleton
    # blockers, with the top cube vertex 111 omitted.
    expected_blockers = {
        (1, 2, 4), (1, 4, 2), (2, 1, 4),
        (2, 4, 1), (4, 1, 2), (4, 2, 1),
    }
    assert {s["blockers"] for s in solutions} == expected_blockers
    assert {s["missing_vertex"] for s in solutions} == {7}

    vertices = tuple(range(7))
    edges = cube_edges(vertices)
    assert len(edges) == 9
    degrees = {v: sum(v in edge for edge in edges) for v in vertices}
    assert sorted(degrees.values()) == [2, 2, 2, 3, 3, 3, 3]

    # Canonical realization: D_x={x}; labels are complements in {1,2,3}.
    canonical = (1, 2, 4)
    canonical_labels = {
        v: label_for(v, canonical) for v in vertices
    }
    assert canonical_labels == {v: 7 ^ v for v in vertices}
    assert set(canonical_labels.values()) == set(range(1, 8))

    return {
        "enumerated_configurations": len(records),
        "seven_nonempty_distinct_label_configurations": len(solutions),
        "unique_missing_vertex": 7,
        "blocker_families": sorted(expected_blockers),
        "canonical_label_map": canonical_labels,
        "essential_graph_edges": edges,
        "essential_graph_edge_count": len(edges),
        "essential_graph_degree_sequence": sorted(degrees.values()),
        "rigidity": (
            "Within the three-coordinate blocker-incidence model, "
            "seven distinct nonempty labels on seven of eight cube vertices "
            "force the omitted vertex 111 and the three singleton blockers, "
            "up to coordinate permutation."
        ),
        "scope": (
            "Exact classification of this finite incidence model. "
            "It is not a theorem about arbitrary geometric set families "
            "unless their residual labels admit this cube representation."
        ),
    }


if __name__ == "__main__":
    print(verify())
