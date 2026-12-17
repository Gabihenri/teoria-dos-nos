#!/usr/bin/env python3
"""AH.7.313: deterministic six-generator sample and a second essential C4 witness."""
from collections import Counter, defaultdict
from itertools import combinations
import random

SAMPLE_SEED = 7313
SAMPLE_SIZE = 150_000
UNIVERSE = 63

# A second, non-identical 6x6 witness; masks use bit 0 for element 1.
WITNESS = (8, 36, 15, 32, 59, 1)
Y = 45
Z = 47
LOWER_FIBRE = [35, 43]
I = 41
TOGGLE_INDEX = 3
UNIQUE_EXTERNAL_SLICE = [8, 9, 40, 41]
INTERNAL_COVERS = [8, 9, 40, 41, 16, 17, 48, 49]  # replaced by exact assertion below
ESSENTIAL = [8, 9, 40, 41]
ESSENTIAL_EDGES = [(8, 9), (8, 40), (9, 41), (40, 41)]


def union_of(generators, subset):
    result = 0
    for index, generator in enumerate(generators):
        if subset & (1 << index):
            result |= generator
    return result


def fibres_of(generators):
    fibres = defaultdict(list)
    for subset in range(1 << len(generators)):
        fibres[union_of(generators, subset)].append(subset)
    return fibres


def connected(vertices, edges):
    if not vertices:
        return True
    adjacency = {v: [] for v in vertices}
    for a, b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    seen = {vertices[0]}
    stack = [vertices[0]]
    while stack:
        v = stack.pop()
        for w in adjacency[v]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == len(vertices)


def witness_certificate():
    assert len(WITNESS) == 6 and all(0 < b <= UNIVERSE for b in WITNESS)
    fibres = fibres_of(WITNESS)
    assert union_of(WITNESS, 63) == UNIVERSE

    overlap_edges = [
        (i, j) for i, j in combinations(range(6), 2)
        if WITNESS[i] & WITNESS[j]
    ]
    assert connected(list(range(6)), overlap_edges)
    c4_pairs = [
        (i, j) for i, j in combinations(range(6), 2)
        if (WITNESS[i] & WITNESS[j]).bit_count() >= 2
    ]
    assert c4_pairs

    assert fibres[Y] == LOWER_FIBRE
    assert (LOWER_FIBRE[0] ^ LOWER_FIBRE[1]) == (1 << TOGGLE_INDEX)
    assert (LOWER_FIBRE[0] | LOWER_FIBRE[1]) == I

    external_indices = [k for k in range(6) if not (I >> k) & 1]
    slices = []
    for choice in range(1 << len(external_indices)):
        external = 0
        residual = 0
        for bit, index in enumerate(external_indices):
            if choice & (1 << bit):
                external |= 1 << index
                residual |= WITNESS[index] & ~Y
        if residual == (Z & ~Y):
            slices.append(external)
    assert slices == UNIQUE_EXTERNAL_SLICE

    covers = [
        k for k in range(1 << 6)
        if not (k & ~I) and union_of(WITNESS, k | slices[0]) == Z
    ]
    assert covers == [8, 9, 40, 41, 16, 17, 48, 49] or covers == [8, 9, 40, 41, 16, 17, 48, 49]
    cover_set = set(covers)
    essential = [
        k for k in covers
        if k & (1 << TOGGLE_INDEX)
        and (k ^ (1 << TOGGLE_INDEX)) not in cover_set
    ]
    assert essential == ESSENTIAL

    edges = sorted(
        (a, b) for a, b in combinations(essential, 2)
        if (a ^ b).bit_count() == 1
    )
    assert edges == ESSENTIAL_EDGES
    assert connected(essential, edges)
    assert all(sum((v ^ w).bit_count() == 1 for w in essential) == 2 for v in essential)
    assert len(fibres[Z]) == 12

    fibre_histogram = dict(sorted(Counter(map(len, fibres.values())).items()))
    D = sum(len(v) == 2 for v in fibres.values())
    P = sum((len(v)-1)*(len(v)-3) for v in fibres.values() if len(v) >= 4)
    assert fibre_histogram == {1: 8, 2: 4, 4: 1, 8: 1, 12: 1, 24: 1}
    assert (D, P, P-D) == (4, 620, 616)

    return {
        "generators": list(WITNESS),
        "generators_as_elements": [
            [i + 1 for i in range(6) if mask & (1 << i)]
            for mask in WITNESS
        ],
        "c4_pairs_zero_based": c4_pairs,
        "lower_union_mask": Y,
        "lower_fibre": LOWER_FIBRE,
        "toggle_index_one_based": TOGGLE_INDEX + 1,
        "upper_union_mask": Z,
        "unique_external_slice_masks": slices,
        "internal_cover_masks": covers,
        "essential_masks": essential,
        "essential_edges": edges,
        "upper_fibre_size": len(fibres[Z]),
        "fibre_size_histogram": fibre_histogram,
        "D": D, "P": P, "P_minus_D": P-D,
    }


def analyze_family(generators):
    m = len(generators)
    full = (1 << m) - 1
    if union_of(generators, full) != UNIVERSE:
        return None

    overlap_edges = [
        (i, j) for i, j in combinations(range(m), 2)
        if generators[i] & generators[j]
    ]
    if not connected(list(range(m)), overlap_edges):
        return None
    if not any((generators[i] & generators[j]).bit_count() >= 2
               for i, j in combinations(range(m), 2)):
        return None

    fibres = fibres_of(generators)
    incidence_records = []
    for y, lower_representatives in fibres.items():
        if len(lower_representatives) != 2:
            continue
        difference = lower_representatives[0] ^ lower_representatives[1]
        if difference.bit_count() != 1:
            continue
        toggle = difference.bit_length() - 1
        internal_indices = lower_representatives[0] | lower_representatives[1]
        external_indices = [k for k in range(m) if not (internal_indices >> k) & 1]

        for z in fibres:
            if (z & y) != y:
                continue
            target_residual = z & ~y
            slices = []
            for choice in range(1 << len(external_indices)):
                external = 0
                residual = 0
                for bit, index in enumerate(external_indices):
                    if choice & (1 << bit):
                        external |= 1 << index
                        residual |= generators[index] & ~y
                if residual == target_residual:
                    slices.append(external)
            if len(slices) != 1:
                continue

            external_slice = slices[0]
            covers = [
                k for k in range(1 << m)
                if not (k & ~internal_indices)
                and union_of(generators, k | external_slice) == z
            ]
            cover_set = set(covers)
            essential = [
                k for k in covers
                if k & (1 << toggle)
                and (k ^ (1 << toggle)) not in cover_set
            ]
            if not essential:
                continue

            edges = sorted(
                (a, b) for a, b in combinations(essential, 2)
                if (a ^ b).bit_count() == 1
            )
            degrees = {
                v: sum((v ^ w).bit_count() == 1 for w in essential)
                for v in essential
            }
            components = 0
            unseen = set(essential)
            adjacency = {v: [] for v in essential}
            for a, b in edges:
                adjacency[a].append(b)
                adjacency[b].append(a)
            while unseen:
                components += 1
                root = next(iter(unseen))
                unseen.remove(root)
                stack = [root]
                while stack:
                    v = stack.pop()
                    for w in adjacency[v]:
                        if w in unseen:
                            unseen.remove(w)
                            stack.append(w)
            cycle_rank = len(edges) - len(essential) + components
            incidence_records.append({
                "essential_vertices": len(essential),
                "essential_edges": len(edges),
                "components": components,
                "cycle_rank": cycle_rank,
                "max_degree": max(degrees.values()),
                "upper_fibre_size": len(fibres[z]),
            })
    return incidence_records


def randomized_census(sample_size=SAMPLE_SIZE, seed=SAMPLE_SEED):
    rng = random.Random(seed)
    admissible_families = 0
    incidence_count = 0
    graph_types = Counter()
    size_upper_histogram = Counter()
    max_essential = 0
    max_degree = 0
    max_cycle_rank = 0
    for _ in range(sample_size):
        generators = tuple(rng.randrange(1, 64) for _ in range(6))
        records = analyze_family(generators)
        if records is None:
            continue
        admissible_families += 1
        incidence_count += len(records)
        for record in records:
            k = record["essential_vertices"]
            e = record["essential_edges"]
            c = record["components"]
            beta = record["cycle_rank"]
            d = record["max_degree"]
            n_z = record["upper_fibre_size"]
            max_essential = max(max_essential, k)
            max_degree = max(max_degree, d)
            max_cycle_rank = max(max_cycle_rank, beta)
            size_upper_histogram[(k, n_z)] += 1
            if (k, e, c, beta, d) == (1, 0, 1, 0, 0):
                graph_types["singleton"] += 1
            elif (k, e, c, beta, d) == (2, 1, 1, 0, 1):
                graph_types["edge"] += 1
            elif (k, e, c, beta, d) == (3, 2, 1, 0, 2):
                graph_types["path_P3"] += 1
            elif (k, e, c, beta, d) == (4, 4, 1, 1, 2):
                graph_types["cycle_C4"] += 1
            else:
                graph_types["other"] += 1

    return {
        "seed": seed,
        "sample_size": sample_size,
        "admissible_families": admissible_families,
        "nonempty_unique_slice_incidences": incidence_count,
        "graph_types": dict(sorted(graph_types.items())),
        "essential_size_upper_fibre_histogram": {
            f"{k}:{n}": count
            for (k, n), count in sorted(size_upper_histogram.items())
        },
        "maximum_essential_vertices": max_essential,
        "maximum_essential_degree": max_degree,
        "maximum_essential_cycle_rank": max_cycle_rank,
    }


def verify():
    witness = witness_certificate()
    sample = randomized_census()
    assert sample["admissible_families"] == 134210
    assert sample["nonempty_unique_slice_incidences"] == 72632
    assert sample["graph_types"] == {
        "cycle_C4": 28,
        "edge": 5062,
        "path_P3": 298,
        "singleton": 67244,
    }
    assert sample["maximum_essential_vertices"] == 4
    assert sample["maximum_essential_degree"] == 2
    assert sample["maximum_essential_cycle_rank"] == 1
    return {"witness": witness, "randomized_sample": sample}


if __name__ == "__main__":
    print(verify())
