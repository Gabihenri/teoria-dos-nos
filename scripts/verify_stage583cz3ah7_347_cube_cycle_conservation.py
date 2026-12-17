#!/usr/bin/env python3
"""AH.7.347: cube graph, edge labels, and coordinate conservation."""
from itertools import combinations

B = (9, 18, 36, 7, 216, 360, 512, 513, 514, 516)
Z = 511
J = 48
TOGGLE = 3
VERTICES = tuple(range(8, 15))
EXPECTED_LABELS = {
    8: 0b111, 9: 0b110, 10: 0b101, 11: 0b100,
    12: 0b011, 13: 0b010, 14: 0b001,
}
EXPECTED_EDGES = (
    (8, 9), (8, 10), (8, 12), (9, 11), (9, 13),
    (10, 11), (10, 14), (12, 13), (12, 14),
)
SQUARES = (
    (8, 9, 11, 10, 8),
    (8, 9, 13, 12, 8),
    (8, 10, 14, 12, 8),
)


def union(indices):
    value = 0
    for index, generator in enumerate(B):
        if indices >> index & 1:
            value |= generator
    return value


def elements(mask):
    return tuple(i + 1 for i in range(10) if mask >> i & 1)


def residual(vertex):
    return Z & ~union((vertex ^ (1 << TOGGLE)) | J)


def verify():
    labels = {vertex: residual(vertex) for vertex in VERTICES}
    assert labels == EXPECTED_LABELS

    edges = tuple(sorted(
        (a, b) for a, b in combinations(VERTICES, 2)
        if (a ^ b).bit_count() == 1
    ))
    assert edges == EXPECTED_EDGES
    assert len(edges) - len(VERTICES) + 1 == 3

    # The residual labels identify the essential graph with Q_3 minus 000.
    label_edges = tuple(sorted(
        tuple(sorted((labels[a], labels[b])))
        for a, b in edges
    ))
    expected_label_edges = tuple(sorted(
        tuple(sorted((a, b)))
        for a, b in combinations(range(1, 8), 2)
        if (a ^ b).bit_count() == 1
    ))
    assert label_edges == expected_label_edges

    edge_data = []
    for a, b in edges:
        low, high = (a, b) if a < b else (b, a)
        added_index = (low ^ high).bit_length() - 1
        removed = labels[low] & ~labels[high]
        overlap = B[added_index] & B[TOGGLE]
        assert removed == overlap
        assert removed.bit_count() == 1
        edge_data.append((low, high, added_index + 1, removed))

    # Each square closes coordinatewise: every removed coordinate is
    # restored on the reverse traversal of the corresponding edge.
    square_data = []
    for cycle in SQUARES:
        traversed = []
        signed_balance = [0, 0, 0]
        for a, b in zip(cycle, cycle[1:]):
            before, after = labels[a], labels[b]
            if before & ~after:
                delta = before & ~after
                direction = -1
            else:
                delta = after & ~before
                direction = 1
            assert delta.bit_count() == 1
            coordinate = delta.bit_length() - 1
            signed_balance[coordinate] += direction
            traversed.append((a, b, coordinate + 1, direction))
        assert signed_balance == [0, 0, 0]
        square_data.append({
            "cycle": cycle,
            "edge_transitions": traversed,
            "coordinate_balance": signed_balance,
        })

    # All three independent cycles are the cube's three square faces
    # containing the top vertex 111.
    assert len(SQUARES) == 3
    assert len({tuple(sorted(cycle[:-1])) for cycle in SQUARES}) == 3

    return {
        "labels_as_subsets_of_B4": {
            str(v): list(elements(labels[v])) for v in VERTICES
        },
        "graph_vertices": len(VERTICES),
        "graph_edges": len(edges),
        "cycle_rank": len(edges) - len(VERTICES) + 1,
        "graph_isomorphism": "Q3 with the empty-label vertex removed",
        "edge_transition_rule": (
            "Adding internal generator Bj removes exactly Bi intersect Bj "
            "from the residual label."
        ),
        "edge_transition_certificate": [
            {"vertices": [a, b], "added_generator": j,
             "removed_coordinates": list(elements(delta))}
            for a, b, j, delta in edge_data
        ],
        "independent_square_cycles": square_data,
        "all_cycle_coordinate_balances_zero": True,
        "conclusion": (
            "The seven-label essential graph is the punctured 3-cube; "
            "its three independent square cycles satisfy exact "
            "coordinatewise transition conservation."
        ),
        "scope": (
            "Exact combinatorial statement about the AH.7.335 set system. "
            "It does not encode crossings, over-under data, embeddings, "
            "ambient isotopy, or Reidemeister moves, and is not a theorem "
            "about realizability by knot diagrams."
        ),
    }


if __name__ == "__main__":
    print(verify())
