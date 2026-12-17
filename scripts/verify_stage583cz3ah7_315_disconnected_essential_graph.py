#!/usr/bin/env python3
"""AH.7.315: exact disconnected essential-graph witness and seeded 9x9 census."""
from collections import Counter, defaultdict
from itertools import combinations
import random

WITNESS = (281, 12, 35, 480, 386, 213, 105, 249, 233)
UNIVERSE = 511
Y, Z, INTERNAL, TOGGLE, EXTERNAL_SLICE = 483, 503, 28, 4, 32
LOWER_FIBRE = [12, 28]
INTERNAL_COVERS = [12, 20, 24, 28]
ESSENTIAL = [20, 24]
UPPER_FIBRE = [44, 52, 56, 60]
SAMPLE_SEED, SAMPLE_SIZE = 9315, 10_000


def union_of(generators, subset):
    result = 0
    for i, generator in enumerate(generators):
        if subset & (1 << i):
            result |= generator
    return result


def fibres_of(generators):
    fibres = defaultdict(list)
    for subset in range(1 << len(generators)):
        fibres[union_of(generators, subset)].append(subset)
    return fibres


def component_count(vertices, edges):
    adjacency = {v: [] for v in vertices}
    for a, b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            v = stack.pop()
            for w in adjacency[v]:
                if w in unseen:
                    unseen.remove(w)
                    stack.append(w)
    return count


def witness_certificate():
    g = WITNESS
    m = len(g)
    full = (1 << m) - 1
    assert m == 9 and all(0 < x <= UNIVERSE for x in g)
    fibres = fibres_of(g)
    assert union_of(g, full) == UNIVERSE

    overlap = [
        (i, j, g[i] & g[j])
        for i, j in combinations(range(m), 2) if g[i] & g[j]
    ]
    assert component_count(list(range(m)), [(i, j) for i, j, _ in overlap]) == 1
    c4_pairs = [(i + 1, j + 1, mask) for i, j, mask in overlap
                if mask.bit_count() >= 2]
    assert (4, 5, 384) in c4_pairs

    assert fibres[Y] == LOWER_FIBRE
    assert (LOWER_FIBRE[0] ^ LOWER_FIBRE[1]) == (1 << TOGGLE)
    assert (LOWER_FIBRE[0] | LOWER_FIBRE[1]) == INTERNAL

    external_indices = [i for i in range(m) if not (INTERNAL >> i) & 1]
    slices = []
    for choice in range(1 << len(external_indices)):
        selected = residual = 0
        for bit, index in enumerate(external_indices):
            if choice & (1 << bit):
                selected |= 1 << index
                residual |= g[index] & ~Y
        if residual == (Z & ~Y):
            slices.append(selected)
    assert slices == [EXTERNAL_SLICE]

    covers = [
        k for k in range(1 << m)
        if not (k & ~INTERNAL)
        and union_of(g, k | EXTERNAL_SLICE) == Z
    ]
    assert covers == INTERNAL_COVERS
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
    assert edges == []
    assert component_count(essential, edges) == 2
    assert fibres[Z] == UPPER_FIBRE

    histogram = dict(sorted(Counter(map(len, fibres.values())).items()))
    D = sum(len(reps) == 2 for reps in fibres.values())
    P = sum((len(reps) - 1) * (len(reps) - 3)
            for reps in fibres.values() if len(reps) >= 4)
    assert histogram == {
        1: 33, 2: 6, 3: 3, 4: 3, 15: 1, 17: 1,
        18: 2, 19: 1, 32: 1, 48: 2, 63: 1, 64: 1, 232: 1
    }
    assert (D, P, P - D) == (6, 61661, 61655)
    return {
        "generators_masks": list(g),
        "generators_as_sets": [
            [i + 1 for i in range(m) if mask & (1 << i)] for mask in g
        ],
        "C4_pairs_one_based": c4_pairs,
        "lower_union": Y,
        "lower_fibre": fibres[Y],
        "toggle_index_one_based": TOGGLE + 1,
        "internal_index_mask": INTERNAL,
        "upper_union": Z,
        "unique_external_slice_mask": EXTERNAL_SLICE,
        "internal_covers": covers,
        "essential_vertices": essential,
        "essential_edges": edges,
        "essential_components": 2,
        "upper_fibre": fibres[Z],
        "upper_fibre_size": len(fibres[Z]),
        "distinct_unions": len(fibres),
        "fibre_size_histogram": histogram,
        "D": D, "P": P, "P_minus_D": P - D,
    }


def analyze_family(g):
    m = len(g)
    full = (1 << m) - 1
    unions = [0] * (1 << m)
    for subset in range(1, 1 << m):
        lowbit = subset & -subset
        unions[subset] = unions[subset ^ lowbit] | g[lowbit.bit_length() - 1]
    if unions[full] != full:
        return None

    overlap_edges = []
    has_c4 = False
    for i, j in combinations(range(m), 2):
        intersection = g[i] & g[j]
        if intersection:
            overlap_edges.append((i, j))
        if intersection.bit_count() >= 2:
            has_c4 = True
    if not has_c4 or component_count(list(range(m)), overlap_edges) != 1:
        return None

    fibres = defaultdict(list)
    for subset, union in enumerate(unions):
        fibres[union].append(subset)

    records = []
    for y, representatives in fibres.items():
        if len(representatives) != 2:
            continue
        difference = representatives[0] ^ representatives[1]
        if difference & (difference - 1):
            continue
        toggle = difference.bit_length() - 1
        internal = representatives[0] | representatives[1]
        external_indices = [i for i in range(m) if not (internal >> i) & 1]
        slices_by_residual = defaultdict(list)
        for choice in range(1 << len(external_indices)):
            selected = residual = 0
            for bit, index in enumerate(external_indices):
                if choice & (1 << bit):
                    selected |= 1 << index
                    residual |= g[index] & ~y
            slices_by_residual[residual].append(selected)

        for z in fibres:
            if (z & y) != y:
                continue
            slices = slices_by_residual.get(z & ~y, [])
            if len(slices) != 1:
                continue
            external_slice = slices[0]
            covers = [
                k for k in range(1 << m)
                if not (k & ~internal) and unions[k | external_slice] == z
            ]
            cover_set = set(covers)
            essential = [
                k for k in covers
                if (k & (1 << toggle))
                and (k ^ (1 << toggle)) not in cover_set
            ]
            if not essential:
                continue
            edges = [
                (a, b) for a, b in combinations(essential, 2)
                if (a ^ b).bit_count() == 1
            ]
            degrees = {
                v: sum((v ^ w).bit_count() == 1 for w in essential)
                for v in essential
            }
            records.append({
                "vertices": len(essential),
                "edges": len(edges),
                "components": component_count(essential, edges),
                "cycle_rank": len(edges) - len(essential)
                    + component_count(essential, edges),
                "max_degree": max(degrees.values()),
            })
    return records


def randomized_census(sample_size=SAMPLE_SIZE, seed=SAMPLE_SEED):
    rng = random.Random(seed)
    admissible = incidence_count = 0
    components = Counter()
    max_vertices = max_degree = max_cycle_rank = 0
    for _ in range(sample_size):
        g = tuple(rng.randrange(1, UNIVERSE + 1) for _ in range(9))
        records = analyze_family(g)
        if records is None:
            continue
        admissible += 1
        incidence_count += len(records)
        for record in records:
            components[record["components"]] += 1
            max_vertices = max(max_vertices, record["vertices"])
            max_degree = max(max_degree, record["max_degree"])
            max_cycle_rank = max(max_cycle_rank, record["cycle_rank"])
    return {
        "seed": seed,
        "sample_size": sample_size,
        "admissible_families": admissible,
        "essential_incidences": incidence_count,
        "component_histogram": dict(sorted(components.items())),
        "maximum_essential_vertices": max_vertices,
        "maximum_essential_degree": max_degree,
        "maximum_essential_cycle_rank": max_cycle_rank,
    }


def verify():
    witness = witness_certificate()
    sample = randomized_census()
    assert sample == {
        "seed": 9315,
        "sample_size": 10000,
        "admissible_families": 9832,
        "essential_incidences": 23434,
        "component_histogram": {1: 23223, 2: 211},
        "maximum_essential_vertices": 6,
        "maximum_essential_degree": 3,
        "maximum_essential_cycle_rank": 2,
    }
    return {"witness": witness, "randomized_census": sample}


if __name__ == "__main__":
    print(verify())
