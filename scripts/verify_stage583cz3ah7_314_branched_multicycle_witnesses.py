#!/usr/bin/env python3
"""AH.7.314: exact certificates for branched and multi-cycle essential graphs in 7x7."""
from collections import Counter, defaultdict
from itertools import combinations

UNIVERSE = 127
CASES = {
    "branched_unicyclic": {
        "generators": (46, 33, 65, 81, 68, 66, 117),
        "Y": 103, "Z": 111, "toggle": 2, "J": 1,
        "lower_fibre": [50, 54],
        "internal_covers": [4, 6, 18, 20, 22, 34, 36, 38, 50, 52, 54],
        "essential": [4, 6, 20, 36, 52],
        "edges": [(4, 6), (4, 20), (4, 36), (20, 52), (36, 52)],
        "upper_fibre": [5, 7, 19, 21, 23, 35, 37, 39, 51, 53, 55],
        "fibre_histogram": {1: 12, 2: 9, 3: 1, 11: 1, 18: 2, 48: 1},
        "D": 9, "P": 2705,
    },
    "two_cycles_shared_edge": {
        "generators": (17, 4, 48, 108, 79, 65, 82),
        "Y": 117, "Z": 125, "toggle": 0, "J": 8,
        "lower_fibre": [38, 39],
        "internal_covers": [1, 3, 5, 7, 33, 35, 36, 37, 38, 39],
        "essential": [1, 3, 5, 7, 33, 35],
        "edges": [(1, 3), (1, 5), (1, 33), (3, 7), (3, 35), (5, 7), (33, 35)],
        "upper_fibre": [9, 11, 13, 15, 41, 43, 44, 45, 46, 47],
        "fibre_histogram": {1: 16, 2: 5, 3: 4, 4: 3, 10: 1, 12: 1, 56: 1},
        "D": 5, "P": 3086,
    },
}


def union_of(generators, subset):
    result = 0
    for i, generator in enumerate(generators):
        if subset & (1 << i):
            result |= generator
    return result


def components(vertices, edges):
    adjacency = {v: [] for v in vertices}
    for a, b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        root = unseen.pop()
        stack = [root]
        while stack:
            v = stack.pop()
            for w in adjacency[v]:
                if w in unseen:
                    unseen.remove(w)
                    stack.append(w)
    return count


def verify_case(name, case):
    g = case["generators"]
    m = len(g)
    assert m == 7 and all(0 < x <= UNIVERSE for x in g)

    fibres = defaultdict(list)
    for subset in range(1 << m):
        fibres[union_of(g, subset)].append(subset)

    assert union_of(g, (1 << m) - 1) == UNIVERSE
    overlap_edges = [
        (i, j) for i, j in combinations(range(m), 2) if g[i] & g[j]
    ]
    assert components(list(range(m)), overlap_edges) == 1
    c4_pairs = [
        (i, j, g[i] & g[j]) for i, j in combinations(range(m), 2)
        if (g[i] & g[j]).bit_count() >= 2
    ]
    assert c4_pairs

    y, z, toggle, j_mask = (
        case["Y"], case["Z"], case["toggle"], case["J"]
    )
    assert fibres[y] == case["lower_fibre"]
    lower = fibres[y]
    assert (lower[0] ^ lower[1]) == (1 << toggle)
    internal_indices = lower[0] | lower[1]
    assert internal_indices == (1 << m) - 1 ^ sum(
        1 << i for i in range(m) if not (internal_indices >> i) & 1
    )

    external_indices = [i for i in range(m) if not (internal_indices >> i) & 1]
    slices = []
    for choice in range(1 << len(external_indices)):
        selected = 0
        residual = 0
        for bit, index in enumerate(external_indices):
            if choice & (1 << bit):
                selected |= 1 << index
                residual |= g[index] & ~y
        if residual == (z & ~y):
            slices.append(selected)
    assert slices == [j_mask]

    covers = [
        k for k in range(1 << m)
        if not (k & ~internal_indices) and union_of(g, k | j_mask) == z
    ]
    assert covers == case["internal_covers"]
    cover_set = set(covers)
    essential = [
        k for k in covers
        if (k & (1 << toggle)) and (k ^ (1 << toggle)) not in cover_set
    ]
    assert essential == case["essential"]

    edges = sorted(
        (a, b) for a, b in combinations(essential, 2)
        if (a ^ b).bit_count() == 1
    )
    assert edges == case["edges"]
    degree = {
        v: sum((v ^ w).bit_count() == 1 for w in essential)
        for v in essential
    }
    component_count = components(essential, edges)
    beta = len(edges) - len(essential) + component_count
    assert max(degree.values()) == (3 if name in {
        "branched_unicyclic", "two_cycles_shared_edge"
    } else max(degree.values()))

    assert fibres[z] == case["upper_fibre"]
    fibre_histogram = dict(sorted(Counter(map(len, fibres.values())).items()))
    assert fibre_histogram == case["fibre_histogram"]
    D = sum(len(reps) == 2 for reps in fibres.values())
    P = sum(
        (len(reps) - 1) * (len(reps) - 3)
        for reps in fibres.values() if len(reps) >= 4
    )
    assert D == case["D"] and P == case["P"]

    if name == "branched_unicyclic":
        assert (len(essential), len(edges), beta, max(degree.values())) == (5, 5, 1, 3)
        assert degree == {4: 3, 6: 1, 20: 2, 36: 2, 52: 2}
        assert len(fibres[z]) == 11
    elif name == "two_cycles_shared_edge":
        assert (len(essential), len(edges), beta, max(degree.values())) == (6, 7, 2, 3)
        assert degree == {1: 3, 3: 3, 5: 2, 7: 2, 33: 2, 35: 2}
        # Two induced squares share the edge (1,3).
        assert {(1, 3), (1, 5), (5, 7), (3, 7)}.issubset(set(edges))
        assert {(1, 3), (1, 33), (33, 35), (3, 35)}.issubset(set(edges))
        assert len(fibres[z]) == 10

    return {
        "generators": list(g),
        "generators_as_sets": [
            [i + 1 for i in range(m) if mask & (1 << i)] for mask in g
        ],
        "C4_pairs_zero_based": c4_pairs,
        "lower_union": y,
        "lower_fibre": lower,
        "toggle_index_one_based": toggle + 1,
        "upper_union": z,
        "unique_external_slice": slices,
        "internal_covers": covers,
        "essential_vertices": essential,
        "essential_edges": edges,
        "essential_degrees": degree,
        "essential_components": component_count,
        "essential_cycle_rank": beta,
        "upper_fibre": fibres[z],
        "upper_fibre_size": len(fibres[z]),
        "fibre_histogram": fibre_histogram,
        "D": D, "P": P, "P_minus_D": P - D,
        "number_of_distinct_unions": len(fibres),
    }


def verify():
    return {
        name: verify_case(name, case)
        for name, case in CASES.items()
    }


if __name__ == "__main__":
    print(verify())
