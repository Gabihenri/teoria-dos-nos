#!/usr/bin/env python3
"""AH.7.316: exact 10x10 witness with a cyclic and an acyclic component."""
from collections import Counter, defaultdict
from itertools import combinations

GENERATORS = (539, 340, 762, 742, 257, 26, 322, 429, 448, 921)
UNIVERSE = 1023
Y, Z = 479, 511
INTERNAL, TOGGLE, EXTERNAL_SLICE = 370, 6, 128
LOWER_FIBRE = [306, 370]
COVERS = [34, 50, 66, 82, 96, 98, 112, 114, 288, 290, 304, 306, 322, 338, 352, 354, 368, 370]
ESSENTIAL = [66, 82, 96, 112, 322, 338]
EDGES = [(66, 82), (66, 322), (82, 338), (96, 112), (322, 338)]
UPPER_FIBRE = [162, 178, 194, 210, 224, 226, 240, 242, 416, 418, 432, 434, 450, 466, 480, 482, 496, 498]
FIBRE_HISTOGRAM = {1: 21, 2: 16, 3: 2, 4: 8, 6: 3, 8: 2, 10: 1, 18: 1, 29: 1, 30: 1, 36: 1, 54: 1, 722: 1}


def union_of(subset):
    value = 0
    for i, generator in enumerate(GENERATORS):
        if subset & (1 << i):
            value |= generator
    return value


def components(vertices, edges):
    adjacency = {v: [] for v in vertices}
    for a, b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    unseen = set(vertices)
    result = []
    while unseen:
        root = unseen.pop()
        component = {root}
        stack = [root]
        while stack:
            v = stack.pop()
            for w in adjacency[v]:
                if w in unseen:
                    unseen.remove(w)
                    component.add(w)
                    stack.append(w)
        result.append(sorted(component))
    return sorted(result, key=lambda c: c[0])


def verify():
    m = len(GENERATORS)
    full = (1 << m) - 1
    assert m == 10 and all(0 < b <= UNIVERSE for b in GENERATORS)

    fibres = defaultdict(list)
    for subset in range(1 << m):
        fibres[union_of(subset)].append(subset)

    assert union_of(full) == UNIVERSE
    overlap = [
        (i, j) for i, j in combinations(range(m), 2)
        if GENERATORS[i] & GENERATORS[j]
    ]
    assert len(components(range(m), overlap)) == 1
    c4_pairs = [
        (i + 1, j + 1, GENERATORS[i] & GENERATORS[j])
        for i, j in combinations(range(m), 2)
        if (GENERATORS[i] & GENERATORS[j]).bit_count() >= 2
    ]
    assert (8, 9, 384) in c4_pairs

    assert fibres[Y] == LOWER_FIBRE
    assert LOWER_FIBRE[0] ^ LOWER_FIBRE[1] == (1 << TOGGLE)
    assert LOWER_FIBRE[0] | LOWER_FIBRE[1] == INTERNAL

    external_indices = [i for i in range(m) if not (INTERNAL >> i) & 1]
    slices = []
    for choice in range(1 << len(external_indices)):
        selected = residual = 0
        for bit, index in enumerate(external_indices):
            if choice & (1 << bit):
                selected |= 1 << index
                residual |= GENERATORS[index] & ~Y
        if residual == (Z & ~Y):
            slices.append(selected)
    assert slices == [EXTERNAL_SLICE]
    assert (GENERATORS[7] & ~Y) == (Z & ~Y)

    covers = [
        k for k in range(1 << m)
        if not (k & ~INTERNAL)
        and union_of(k | EXTERNAL_SLICE) == Z
    ]
    assert covers == COVERS
    cover_set = set(covers)
    essential = [
        k for k in covers
        if (k & (1 << TOGGLE))
        and (k ^ (1 << TOGGLE)) not in cover_set
    ]
    assert essential == ESSENTIAL
    edges = sorted(
        (a, b) for a, b in combinations(essential, 2)
        if (a ^ b).bit_count() == 1
    )
    assert edges == EDGES
    comps = components(essential, edges)
    assert comps == [[66, 82, 322, 338], [96, 112]]
    degrees = {
        v: sum((v ^ w).bit_count() == 1 for w in essential)
        for v in essential
    }
    assert degrees == {66: 2, 82: 2, 96: 1, 112: 1, 322: 2, 338: 2}
    cycle_rank = len(edges) - len(essential) + len(comps)
    assert cycle_rank == 1
    assert fibres[Z] == UPPER_FIBRE

    histogram = dict(sorted(Counter(map(len, fibres.values())).items()))
    assert histogram == FIBRE_HISTOGRAM
    D = sum(len(reps) == 2 for reps in fibres.values())
    P = sum((len(reps) - 1) * (len(reps) - 3)
            for reps in fibres.values() if len(reps) >= 4)
    assert len(fibres) == 59
    assert (D, P, P - D) == (16, 524225, 524209)

    return {
        "generators_masks": list(GENERATORS),
        "generators_as_sets": [
            [i + 1 for i in range(m) if mask & (1 << i)]
            for mask in GENERATORS
        ],
        "universe": list(range(1, m + 1)),
        "C4_pairs_one_based": c4_pairs,
        "lower_union": Y,
        "lower_fibre": fibres[Y],
        "toggle_index_one_based": TOGGLE + 1,
        "internal_indices_mask": INTERNAL,
        "upper_union": Z,
        "unique_external_slice_mask": EXTERNAL_SLICE,
        "covers": covers,
        "essential_vertices": essential,
        "essential_edges": edges,
        "essential_components": comps,
        "component_sizes": [len(c) for c in comps],
        "degrees": degrees,
        "cycle_rank": cycle_rank,
        "upper_fibre": fibres[Z],
        "upper_fibre_size": len(fibres[Z]),
        "distinct_unions": len(fibres),
        "fibre_size_histogram": histogram,
        "D": D, "P": P, "P_minus_D": P - D,
    }


if __name__ == "__main__":
    print(verify())
