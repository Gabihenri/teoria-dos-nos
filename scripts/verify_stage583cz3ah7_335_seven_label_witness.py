#!/usr/bin/env python3
"""AH.7.335 exact 10x10 witness attaining all seven residual labels."""
from itertools import combinations

# Bit positions encode U={1,...,10}; generator indices are zero-based.
GENERATORS = (
    9,    # B1 = {1,4}
    18,   # B2 = {2,5}
    36,   # B3 = {3,6}
    7,    # B4 = {1,2,3}, redundant toggle
    216,  # B5 = {4,5,7,8}
    360,  # B6 = {4,6,7,9}
    512,  # B7 = {10}
    513,  # B8 = {1,10}
    514,  # B9 = {2,10}
    516,  # B10 = {3,10}
)
UNIVERSE = (1 << 10) - 1
LOWER = 63
UPPER = 511
INTERNAL = 15
LOWER_BASE = 7
TOGGLE = 3
EXTERNAL_SLICE = 48
LOWER_FIBRE = (7, 15)
UPPER_FIBRE = tuple(range(55, 64))
COVERS = tuple(range(7, 16))
ESSENTIAL = tuple(range(8, 15))
LABELS = {
    8: 7,
    9: 6,
    10: 5,
    11: 4,
    12: 3,
    13: 2,
    14: 1,
}
EDGES = (
    (8, 9), (8, 10), (8, 12),
    (9, 11), (9, 13), (10, 11),
    (10, 14), (12, 13), (12, 14),
)


def elements(mask):
    return tuple(i + 1 for i in range(10) if mask & (1 << i))


def union_of(indices):
    result = 0
    for i, generator in enumerate(GENERATORS):
        if indices & (1 << i):
            result |= generator
    return result


def all_fibres():
    fibres = {}
    for indices in range(1 << len(GENERATORS)):
        fibres.setdefault(union_of(indices), []).append(indices)
    return fibres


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


def verify():
    assert len(GENERATORS) == 10
    assert len(set(GENERATORS)) == 10
    assert all(0 < item <= UNIVERSE for item in GENERATORS)
    assert union_of((1 << 10) - 1) == UNIVERSE
    assert GENERATORS[TOGGLE].bit_count() == 3
    assert elements(GENERATORS[TOGGLE]) == (1, 2, 3)

    overlap_edges = tuple(
        (i, j) for i, j in combinations(range(10), 2)
        if GENERATORS[i] & GENERATORS[j]
    )
    assert len(components(range(10), overlap_edges)) == 1
    assert max(
        (GENERATORS[i] & GENERATORS[j]).bit_count()
        for i, j in combinations(range(10), 2)
    ) >= 2

    fibres = all_fibres()
    assert tuple(fibres[LOWER]) == LOWER_FIBRE
    assert tuple(fibres[UPPER]) == UPPER_FIBRE
    assert LOWER_BASE | (1 << TOGGLE) == INTERNAL
    assert union_of(LOWER_BASE) == LOWER
    assert union_of(INTERNAL) == LOWER

    outside = ((1 << 10) - 1) ^ INTERNAL
    matching_slices = tuple(
        subset for subset in range(1 << 10)
        if not (subset & ~outside)
        and union_of(INTERNAL | subset) == UPPER
    )
    assert matching_slices == (EXTERNAL_SLICE,)
    assert UPPER & ~union_of(EXTERNAL_SLICE) == GENERATORS[TOGGLE]

    covers = tuple(
        subset for subset in range(1 << 10)
        if not (subset & ~INTERNAL)
        and union_of(subset | EXTERNAL_SLICE) == UPPER
    )
    assert covers == COVERS

    essential = tuple(
        subset for subset in covers
        if subset & (1 << TOGGLE)
        and (subset ^ (1 << TOGGLE)) not in covers
    )
    assert essential == ESSENTIAL

    labels = {
        subset: UPPER & ~union_of(
            (subset ^ (1 << TOGGLE)) | EXTERNAL_SLICE
        )
        for subset in essential
    }
    assert labels == LABELS
    assert all(label and not (label & ~GENERATORS[TOGGLE])
               for label in labels.values())
    assert set(labels.values()) == set(range(1, 8))

    edges = tuple(sorted(
        (left, right)
        for left, right in combinations(essential, 2)
        if (left ^ right).bit_count() == 1
    ))
    assert edges == EDGES
    comps = components(essential, edges)
    assert comps == (ESSENTIAL,)

    for left, right in edges:
        a, b = labels[left], labels[right]
        assert (a & b) in (a, b)

    return {
        "universe": list(elements(UNIVERSE)),
        "generators_as_sets": [list(elements(item)) for item in GENERATORS],
        "overlap_graph_connected": True,
        "maximum_pair_intersection_at_least_two": True,
        "toggle_generator_index_one_based": TOGGLE + 1,
        "toggle_generator": list(elements(GENERATORS[TOGGLE])),
        "lower_union": list(elements(LOWER)),
        "lower_fibre": list(LOWER_FIBRE),
        "internal_indices": INTERNAL,
        "upper_union": list(elements(UPPER)),
        "upper_fibre": list(UPPER_FIBRE),
        "unique_external_slice": EXTERNAL_SLICE,
        "external_slice_as_indices": list(elements(EXTERNAL_SLICE)),
        "covers": list(COVERS),
        "essential_vertices": list(ESSENTIAL),
        "essential_edges": [list(edge) for edge in EDGES],
        "essential_components": [list(component) for component in comps],
        "residual_labels": {
            str(vertex): list(elements(label))
            for vertex, label in labels.items()
        },
        "distinct_nonempty_residual_labels": len(set(labels.values())),
        "all_seven_nonempty_subsets_realized": True,
        "every_essential_edge_has_comparable_labels": True,
        "scope": (
            "exact 10-generator family on a 10-element universe, with "
            "connected generator-overlap graph, a pairwise intersection "
            "of size at least two, exact two-member lower fibre, unique "
            "external slice, and one connected essential component"
        ),
    }


if __name__ == "__main__":
    print(verify())
