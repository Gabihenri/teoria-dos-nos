#!/usr/bin/env python3
"""AH.7.337 exact decomposition of the upper fibre in the AH.7.335 mutation class."""
from collections import Counter
from itertools import combinations

BASE = (9, 18, 36, 7, 216, 360, 512, 513, 514, 516)
UNIVERSE = (1 << 10) - 1
LOWER = 63
UPPER = 511
INTERNAL = 15
TOGGLE_BIT = 8
EXTERNAL_SLICE = 48
MUTABLE_GENERATORS = 6
ELEMENT_BITS = 10
MAX_RADIUS = 3


def unions_table(generators):
    values = [0] * (1 << len(generators))
    for subset in range(1, len(values)):
        bit = subset & -subset
        index = bit.bit_length() - 1
        values[subset] = values[subset ^ bit] | generators[index]
    return values


def components(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        root = min(unseen)
        unseen.remove(root)
        stack = [root]
        while stack:
            vertex = stack.pop()
            for neighbour in adjacency[vertex] & unseen:
                unseen.remove(neighbour)
                stack.append(neighbour)
    return count


def inspect_family(generators):
    if len(set(generators)) != 10 or any(not value for value in generators):
        return None
    unions = unions_table(generators)
    lower_fibre = tuple(i for i, value in enumerate(unions) if value == LOWER)
    if lower_fibre != (7, 15):
        return None

    outside = UNIVERSE ^ INTERNAL
    slices = tuple(
        subset for subset in range(1 << 10)
        if not (subset & ~outside)
        and unions[INTERNAL | subset] == UPPER
    )
    if slices != (EXTERNAL_SLICE,):
        return None

    covers = tuple(
        subset for subset in range(1 << 10)
        if not (subset & ~INTERNAL)
        and unions[subset | EXTERNAL_SLICE] == UPPER
    )
    essential = tuple(
        subset for subset in covers
        if subset & TOGGLE_BIT and (subset ^ TOGGLE_BIT) not in covers
    )
    if len(essential) != 7:
        return None

    labels = {
        subset: UPPER & ~unions[
            (subset ^ TOGGLE_BIT) | EXTERNAL_SLICE
        ]
        for subset in essential
    }
    if set(labels.values()) != set(range(1, 8)):
        return None

    edges = tuple(
        (left, right) for left, right in combinations(essential, 2)
        if (left ^ right).bit_count() == 1
    )
    if components(essential, edges) != 1:
        return None
    if any(
        (labels[left] & labels[right]) not in (labels[left], labels[right])
        for left, right in edges
    ):
        return None

    overlap_edges = tuple(
        (i, j) for i, j in combinations(range(10), 2)
        if generators[i] & generators[j]
    )
    if components(range(10), overlap_edges) != 1:
        return None
    if max(
        (generators[i] & generators[j]).bit_count()
        for i, j in combinations(range(10), 2)
    ) < 2:
        return None

    upper_fibre = tuple(i for i, value in enumerate(unions) if value == UPPER)
    return {
        "covers": covers,
        "essential": essential,
        "labels": labels,
        "edges": edges,
        "upper_fibre": upper_fibre,
    }


def enumerate_class():
    coordinates = tuple(
        (generator_index, element_index)
        for generator_index in range(MUTABLE_GENERATORS)
        for element_index in range(ELEMENT_BITS)
    )
    survivors = []
    examined = 0
    for radius in range(MAX_RADIUS + 1):
        mutations_iter = ((),) if radius == 0 else combinations(coordinates, radius)
        for mutations in mutations_iter:
            examined += 1
            candidate = list(BASE)
            for generator_index, element_index in mutations:
                candidate[generator_index] ^= 1 << element_index
            result = inspect_family(tuple(candidate))
            if result is not None:
                survivors.append((radius, tuple(candidate), result))

    assert examined == 36051
    assert len(survivors) == 26
    fibre_sizes = Counter(len(result["upper_fibre"]) for _, _, result in survivors)
    cover_sizes = Counter(len(result["covers"]) for _, _, result in survivors)
    essential_sizes = Counter(len(result["essential"]) for _, _, result in survivors)
    decomposition_counts = Counter()

    for _, _, result in survivors:
        covers = set(result["covers"])
        fibre = set(result["upper_fibre"])
        lifted_covers = {cover | EXTERNAL_SLICE for cover in covers}
        assert len(covers) == 9
        assert len(result["essential"]) == 7
        assert fibre == lifted_covers
        assert len(fibre - lifted_covers) == 0
        assert len(lifted_covers - fibre) == 0
        assert all((member & (UNIVERSE ^ INTERNAL)) == EXTERNAL_SLICE
                   for member in fibre)
        decomposition_counts[(len(result["essential"]), len(covers) - len(result["essential"]))] += 1

    assert dict(fibre_sizes) == {9: 26}
    assert dict(cover_sizes) == {9: 26}
    assert dict(essential_sizes) == {7: 26}
    assert dict(decomposition_counts) == {(7, 2): 26}

    base = inspect_family(BASE)
    assert base is not None
    assert base["covers"] == tuple(range(7, 16))
    assert base["essential"] == tuple(range(8, 15))
    assert base["upper_fibre"] == tuple(range(55, 64))

    return {
        "families_examined": examined,
        "surviving_families": len(survivors),
        "upper_fibre_size_distribution": dict(fibre_sizes),
        "internal_cover_count_distribution": dict(cover_sizes),
        "essential_vertex_count_distribution": dict(essential_sizes),
        "decomposition_essential_plus_boundary_count": {
            "7_essential": decomposition_counts[(7, 2)],
            "2_boundary_covers": decomposition_counts[(7, 2)],
        },
        "fibre_equals_external_slice_lift_of_internal_covers": True,
        "no_additional_external_fibre_representatives": True,
        "base_internal_covers": list(base["covers"]),
        "base_essential_vertices": list(base["essential"]),
        "base_upper_fibre": list(base["upper_fibre"]),
        "scope": (
            "the 36,051-family incidence-mutation neighbourhood of AH.7.335 "
            "from AH.7.336; first six generators mutable by at most three "
            "single-incidence flips, B7-B10 fixed, and all AH.7.336 structural "
            "conditions retained"
        ),
    }


if __name__ == "__main__":
    print(enumerate_class())
