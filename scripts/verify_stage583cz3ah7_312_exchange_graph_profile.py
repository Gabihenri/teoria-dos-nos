#!/usr/bin/env python3
"""AH.7.312: exact exchange-graph and upper-fibre profile of the AH.311 witness."""
from collections import Counter, defaultdict
from itertools import combinations

B = (16, 8, 32, 27, 33, 61)
Y, Z, I, I_INDEX, J = 57, 59, 23, 2, 8
EXPECTED_COVERS = [4, 5, 6, 7, 16, 17, 18, 19, 20, 21, 22, 23]
EXPECTED_ESSENTIAL = [4, 5, 6, 7]
EXPECTED_EDGES = [
    (4, 5), (4, 6), (4, 20), (5, 7), (5, 21),
    (6, 7), (6, 22), (7, 23), (16, 17), (16, 18),
    (16, 20), (17, 19), (17, 21), (18, 19), (18, 22),
    (19, 23), (20, 21), (20, 22), (21, 23), (22, 23),
]
EXPECTED_ESSENTIAL_EDGES = [(4, 5), (4, 6), (5, 7), (6, 7)]
EXPECTED_Z_FIBRE = [12, 13, 14, 15, 24, 25, 26, 27, 28, 29, 30, 31]


def union_of(s):
    result = 0
    for i, generator in enumerate(B):
        if s & (1 << i):
            result |= generator
    return result


def verify():
    fibres = defaultdict(list)
    for s in range(64):
        fibres[union_of(s)].append(s)

    assert fibres[Y] == [19, 23]
    assert fibres[Z] == EXPECTED_Z_FIBRE

    # The external index set is {4,6}; only J={4} covers Z\\Y.
    external = [k for k in range(6) if not (I >> k) & 1]
    slices = []
    for q in range(1 << len(external)):
        mask = 0
        residual = 0
        for bit, index in enumerate(external):
            if q & (1 << bit):
                mask |= 1 << index
                residual |= B[index] & ~Y
        if residual == (Z & ~Y):
            slices.append(mask)
    assert slices == [J]

    covers = [
        k for k in range(64)
        if not (k & ~I) and union_of(k | J) == Z
    ]
    assert covers == EXPECTED_COVERS

    cover_set = set(covers)
    essential = [
        k for k in covers
        if k & (1 << I_INDEX) and (k ^ (1 << I_INDEX)) not in cover_set
    ]
    assert essential == EXPECTED_ESSENTIAL

    edges = sorted(
        (a, b) for a, b in combinations(covers, 2)
        if (a ^ b).bit_count() == 1
    )
    essential_edges = sorted(
        (a, b) for a, b in combinations(essential, 2)
        if (a ^ b).bit_count() == 1
    )
    assert edges == EXPECTED_EDGES
    assert essential_edges == EXPECTED_ESSENTIAL_EDGES

    degrees = {
        v: sum((v ^ w).bit_count() == 1 for w in covers)
        for v in covers
    }
    essential_degrees = {
        v: sum((v ^ w).bit_count() == 1 for w in essential)
        for v in essential
    }
    degree_histogram = dict(sorted(Counter(degrees.values()).items()))
    assert degree_histogram == {3: 8, 4: 4}
    assert all(degree == 2 for degree in essential_degrees.values())

    # Connectedness follows directly by checking reachability in the finite graph.
    adjacency = {v: [] for v in covers}
    for a, b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    reached = {covers[0]}
    stack = [covers[0]]
    while stack:
        v = stack.pop()
        for w in adjacency[v]:
            if w not in reached:
                reached.add(w)
                stack.append(w)
    assert reached == set(covers)

    # Cycle rank beta_1 = |E|-|V|+1 for this connected graph.
    full_cycle_rank = len(edges) - len(covers) + 1
    essential_cycle_rank = len(essential_edges) - len(essential) + 1
    assert full_cycle_rank == 9
    assert essential_cycle_rank == 1

    fibre_sizes = Counter(map(len, fibres.values()))
    assert fibre_sizes == {1: 8, 2: 4, 4: 1, 12: 1, 16: 2}
    D = sum(len(v) == 2 for v in fibres.values())
    P = sum((len(v)-1)*(len(v)-3) for v in fibres.values() if len(v) >= 4)
    assert (D, P, P-D) == (4, 492, 488)

    return {
        "upper_fibre_representatives": fibres[Z],
        "external_slice_masks": slices,
        "internal_cover_masks": covers,
        "full_exchange_vertices": len(covers),
        "full_exchange_edges": len(edges),
        "full_exchange_degree_histogram": degree_histogram,
        "full_exchange_cycle_rank": full_cycle_rank,
        "essential_vertices": essential,
        "essential_edges": essential_edges,
        "essential_degree_histogram": dict(sorted(Counter(essential_degrees.values()).items())),
        "essential_cycle_rank": essential_cycle_rank,
        "fibre_size_histogram": dict(sorted(fibre_sizes.items())),
        "D": D, "P": P, "P_minus_D": P-D,
    }


if __name__ == "__main__":
    print(verify())
