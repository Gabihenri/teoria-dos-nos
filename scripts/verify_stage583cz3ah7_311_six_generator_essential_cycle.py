#!/usr/bin/env python3
"""AH.7.311: minimal 6x6 witness with a cyclic essential exchange graph."""
from itertools import combinations

GENERATORS = (16, 8, 32, 27, 33, 61)
UNIVERSE = 63
Y = 57
Z = 59
I = 23
TOGGLE = 2
J = 8
EXPECTED_FIBRE_Y = [19, 23]
EXPECTED_COVERS = [4, 5, 6, 7, 16, 17, 18, 19, 20, 21, 22, 23]
EXPECTED_ESSENTIAL = [4, 5, 6, 7]


def union_of(subset):
    result = 0
    for index, generator in enumerate(GENERATORS):
        if subset & (1 << index):
            result |= generator
    return result


def fibre(target):
    return [subset for subset in range(64) if union_of(subset) == target]


def connected_graph(vertices, adjacency):
    if not vertices:
        return True
    seen = {vertices[0]}
    stack = [vertices[0]]
    while stack:
        vertex = stack.pop()
        for neighbor in adjacency[vertex]:
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    return len(seen) == len(vertices)


def verify():
    assert len(GENERATORS) == 6
    assert all(0 < generator <= UNIVERSE for generator in GENERATORS)
    assert union_of(63) == UNIVERSE

    overlap_graph = {
        i: [j for j in range(6) if i != j and GENERATORS[i] & GENERATORS[j]]
        for i in range(6)
    }
    assert connected_graph(list(range(6)), overlap_graph)
    c4_pairs = [
        (i, j) for i, j in combinations(range(6), 2)
        if (GENERATORS[i] & GENERATORS[j]).bit_count() >= 2
    ]
    assert c4_pairs

    fy = fibre(Y)
    assert fy == EXPECTED_FIBRE_Y
    assert fy[0] ^ fy[1] == (1 << TOGGLE)
    assert (fy[0] | fy[1]) == I

    external_indices = [i for i in range(6) if not (I >> i) & 1]
    external_slices = []
    for choice in range(1 << len(external_indices)):
        external = 0
        outside_union = 0
        for bit, index in enumerate(external_indices):
            if (choice >> bit) & 1:
                external |= 1 << index
                outside_union |= GENERATORS[index] & ~Y
        if outside_union == (Z & ~Y):
            external_slices.append(external)
    assert external_slices == [J]

    covers = [
        subset for subset in range(64)
        if not (subset & ~I) and union_of(subset | J) == Z
    ]
    assert covers == EXPECTED_COVERS
    cover_set = set(covers)
    essential = [
        subset for subset in covers
        if subset & (1 << TOGGLE)
        and (subset ^ (1 << TOGGLE)) not in cover_set
    ]
    assert essential == EXPECTED_ESSENTIAL

    adjacency = {
        vertex: sorted(
            other for other in covers
            if (vertex ^ other).bit_count() == 1
        )
        for vertex in covers
    }
    essential_adjacency = {
        vertex: sorted(other for other in essential if other in adjacency[vertex])
        for vertex in essential
    }
    assert connected_graph(covers, adjacency)
    assert connected_graph(essential, essential_adjacency)
    essential_edges = sorted(
        (left, right) for left, right in combinations(essential, 2)
        if (left ^ right).bit_count() == 1
    )
    assert essential_edges == [(4, 5), (4, 6), (5, 7), (6, 7)]

    # The essential induced graph is exactly a 4-cycle.
    cycle = [4, 5, 7, 6, 4]
    assert all(
        cycle[k + 1] in essential_adjacency[cycle[k]]
        for k in range(4)
    )
    assert all(len(essential_adjacency[v]) == 2 for v in essential)

    z_fibre = fibre(Z)
    assert len(z_fibre) == 12

    all_fibres = {}
    for subset in range(64):
        all_fibres.setdefault(union_of(subset), []).append(subset)
    double_fibres = sum(len(representatives) == 2 for representatives in all_fibres.values())
    large_capacity = sum(
        (len(representatives) - 1) * (len(representatives) - 3)
        for representatives in all_fibres.values()
        if len(representatives) >= 4
    )
    assert double_fibres == 4
    assert large_capacity == 492

    return {
        "generators_masks": list(GENERATORS),
        "generators_as_elements": [
            [i + 1 for i in range(6) if mask & (1 << i)]
            for mask in GENERATORS
        ],
        "c4_pairs_zero_based": c4_pairs,
        "Y_mask": Y,
        "Y_fibre_masks": fy,
        "toggle_index_one_based": TOGGLE + 1,
        "Z_mask": Z,
        "unique_external_slice_mask": J,
        "internal_cover_masks": covers,
        "internal_exchange_edge_count": sum(map(len, adjacency.values())) // 2,
        "essential_masks": essential,
        "essential_edges": essential_edges,
        "essential_cycle": cycle,
        "Z_fibre_size": len(z_fibre),
        "double_fibre_count": double_fibres,
        "large_fibre_capacity_P": large_capacity,
        "P_minus_D": large_capacity - double_fibres,
    }


if __name__ == "__main__":
    print(verify())
