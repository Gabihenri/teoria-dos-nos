#!/usr/bin/env python3
"""AH.7.336 bounded exact mutation search around the AH.7.335 witness."""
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


def union_of(indices, generators):
    result = 0
    for index, generator in enumerate(generators):
        if indices & (1 << index):
            result |= generator
    return result


def all_unions(generators):
    result = [0] * (1 << len(generators))
    for subset in range(1, len(result)):
        bit = subset & -subset
        index = bit.bit_length() - 1
        result[subset] = result[subset ^ bit] | generators[index]
    return result


def components(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(vertices)
    result = []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        stack = [root]
        component = []
        while stack:
            vertex = stack.pop()
            component.append(vertex)
            for neighbour in adjacency[vertex] & unseen:
                unseen.remove(neighbour)
                stack.append(neighbour)
        result.append(tuple(sorted(component)))
    return tuple(sorted(result))


def structural_signature(generators):
    if len(set(generators)) != 10 or any(not item for item in generators):
        return None
    unions = all_unions(generators)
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
        if subset & TOGGLE_BIT
        and (subset ^ TOGGLE_BIT) not in covers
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

    edges = tuple(sorted(
        (left, right)
        for left, right in combinations(essential, 2)
        if (left ^ right).bit_count() == 1
    ))
    if len(components(essential, edges)) != 1:
        return None
    if any(
        (labels[left] & labels[right]) not in
        (labels[left], labels[right])
        for left, right in edges
    ):
        return None

    overlap_edges = tuple(
        (i, j) for i, j in combinations(range(10), 2)
        if generators[i] & generators[j]
    )
    if len(components(range(10), overlap_edges)) != 1:
        return None
    if max(
        (generators[i] & generators[j]).bit_count()
        for i, j in combinations(range(10), 2)
    ) < 2:
        return None

    upper_fibre = tuple(i for i, value in enumerate(unions) if value == UPPER)
    return {
        "lower_fibre": list(lower_fibre),
        "unique_external_slice": EXTERNAL_SLICE,
        "essential_vertices": list(essential),
        "essential_edges": [list(edge) for edge in edges],
        "upper_fibre": list(upper_fibre),
        "upper_fibre_size": len(upper_fibre),
    }


def mutation_coordinates():
    return tuple(
        (generator_index, element_index)
        for generator_index in range(MUTABLE_GENERATORS)
        for element_index in range(ELEMENT_BITS)
    )


def enumerate_neighbourhood():
    coordinates = mutation_coordinates()
    distribution = Counter()
    radius_counts = Counter()
    examples = []
    examined = 0
    for radius in range(MAX_RADIUS + 1):
        choices = ((),) if radius == 0 else combinations(coordinates, radius)
        for mutations in choices:
            examined += 1
            candidate = list(BASE)
            for generator_index, element_index in mutations:
                candidate[generator_index] ^= 1 << element_index
            signature = structural_signature(tuple(candidate))
            if signature is None:
                continue
            distribution[signature["upper_fibre_size"]] += 1
            radius_counts[radius] += 1
            examples.append({
                "radius": radius,
                "mutations_zero_based": [list(item) for item in mutations],
                "upper_fibre_size": signature["upper_fibre_size"],
                "generators": list(candidate),
            })

    assert examined == 36051
    assert dict(distribution) == {9: 26}
    assert dict(radius_counts) == {0: 1, 1: 2, 2: 13, 3: 10}
    assert all(item["upper_fibre_size"] == 9 for item in examples)
    return {
        "base_witness_upper_fibre_size": 9,
        "mutable_incidence_positions": len(coordinates),
        "maximum_hamming_radius": MAX_RADIUS,
        "candidate_families_examined": examined,
        "families_preserving_all_other_checked_conditions": len(examples),
        "preserving_families_by_radius": {
            str(radius): radius_counts[radius]
            for radius in range(MAX_RADIUS + 1)
        },
        "upper_fibre_size_distribution_among_preserving_families": {
            str(size): count for size, count in sorted(distribution.items())
        },
        "ten_member_upper_fibre_found": False,
        "examples": examples,
        "scope": (
            "exhaustive search over up to three single-incidence flips "
            "among the first six generators; B7 through B10 are fixed; "
            "preserves exact lower fibre, unique external slice, seven "
            "essential vertices and labels, connected essential component, "
            "connected generator-overlap graph, and a pairwise overlap "
            "of size at least two"
        ),
    }


if __name__ == "__main__":
    print(enumerate_neighbourhood())
