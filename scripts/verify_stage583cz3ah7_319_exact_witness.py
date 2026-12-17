#!/usr/bin/env python3
"""AH.7.319 exact certificate: one essential component with three residual labels."""
from itertools import combinations

GENERATORS = (285, 169, 805, 929, 613, 167, 215, 634, 906, 610)
UNIVERSE = 1023
LOWER = 941
UPPER = 957
INTERNAL = 14
TOGGLE = 3
EXTERNAL_SLICE = 1
LOWER_FIBRE = (6, 14)
UPPER_FIBRE = (7, 9, 11, 13, 15)
COVERS = (6, 8, 10, 12, 14)
ESSENTIAL = (8, 10, 12)
EDGES = ((8, 10), (8, 12))
LABELS = {8: 672, 10: 512, 12: 128}


def union_of(mask):
    result = 0
    for i, generator in enumerate(GENERATORS):
        if mask & (1 << i):
            result |= generator
    return result


def components(vertices, edges):
    adjacency = {v: [] for v in vertices}
    for a, b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    unseen = set(vertices)
    result = []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        stack = [root]
        comp = []
        while stack:
            v = stack.pop()
            comp.append(v)
            for w in adjacency[v]:
                if w in unseen:
                    unseen.remove(w)
                    stack.append(w)
        result.append(tuple(sorted(comp)))
    return tuple(sorted(result))


def elements(mask):
    return tuple(i + 1 for i in range(len(GENERATORS)) if mask & (1 << i))


def verify():
    m = len(GENERATORS)
    assert m == 10
    assert all(0 < g <= UNIVERSE for g in GENERATORS)
    assert union_of((1 << m) - 1) == UNIVERSE

    overlap_edges = tuple(
        (i, j) for i, j in combinations(range(m), 2)
        if GENERATORS[i] & GENERATORS[j]
    )
    assert len(components(range(m), overlap_edges)) == 1
    c4_intersections = tuple(
        (i + 1, j + 1, GENERATORS[i] & GENERATORS[j])
        for i, j in combinations(range(m), 2)
        if (GENERATORS[i] & GENERATORS[j]).bit_count() >= 2
    )
    assert c4_intersections

    fibres = {}
    for subset in range(1 << m):
        fibres.setdefault(union_of(subset), []).append(subset)
    assert tuple(fibres[LOWER]) == LOWER_FIBRE
    assert tuple(fibres[UPPER]) == UPPER_FIBRE
    assert LOWER_FIBRE[0] ^ LOWER_FIBRE[1] == (1 << TOGGLE)
    assert LOWER_FIBRE[0] | LOWER_FIBRE[1] == INTERNAL
    assert (UPPER & LOWER) == LOWER
    assert UPPER & ~LOWER == 16

    external_indices = [i for i in range(m) if not (INTERNAL >> i) & 1]
    slices = []
    for choice in range(1 << len(external_indices)):
        selected = residual = 0
        for bit, index in enumerate(external_indices):
            if choice & (1 << bit):
                selected |= 1 << index
                residual |= GENERATORS[index] & ~LOWER
        if residual == (UPPER & ~LOWER):
            slices.append(selected)
    assert slices == [EXTERNAL_SLICE]

    covers = tuple(
        k for k in range(1 << m)
        if (k & ~INTERNAL) == 0
        and union_of(k | EXTERNAL_SLICE) == UPPER
    )
    assert covers == COVERS
    cover_set = set(covers)
    essential = tuple(
        k for k in covers
        if (k & (1 << TOGGLE))
        and (k ^ (1 << TOGGLE)) not in cover_set
    )
    assert essential == ESSENTIAL

    labels = {
        k: UPPER & ~union_of((k ^ (1 << TOGGLE)) | EXTERNAL_SLICE)
        for k in essential
    }
    assert labels == LABELS
    toggle_generator = GENERATORS[TOGGLE]
    assert all(label and not (label & ~toggle_generator) for label in labels.values())

    edges = tuple(sorted(
        (a, b) for a, b in combinations(essential, 2)
        if (a ^ b).bit_count() == 1
    ))
    assert edges == EDGES
    comps = components(essential, edges)
    assert comps == ((8, 10, 12),)

    # The center label strictly contains each leaf label. The two leaf labels
    # are incomparable, so the component has three distinct labels, not a chain.
    assert labels[10] != labels[8] and (labels[10] & labels[8]) == labels[10]
    assert labels[12] != labels[8] and (labels[12] & labels[8]) == labels[12]
    assert (labels[10] & labels[12]) not in (labels[10], labels[12])

    return {
        "generators_as_sets": [elements(g) for g in GENERATORS],
        "universe": elements(UNIVERSE),
        "c4_intersections_one_based": [
            [i, j, list(elements(intersection))]
            for i, j, intersection in c4_intersections
        ],
        "lower_union": list(elements(LOWER)),
        "lower_fibre": list(LOWER_FIBRE),
        "upper_union": list(elements(UPPER)),
        "upper_fibre": list(UPPER_FIBRE),
        "unique_external_slice": EXTERNAL_SLICE,
        "internal_covers": list(COVERS),
        "essential_vertices": list(ESSENTIAL),
        "essential_edges": [list(edge) for edge in EDGES],
        "components": [list(comp) for comp in comps],
        "residual_labels_as_sets": {
            k: list(elements(label)) for k, label in labels.items()
        },
        "distinct_residual_label_count": len(set(labels.values())),
        "same_component_comparable_pairs": [[8, 10], [8, 12]],
        "leaf_labels_incomparable": True,
    }


if __name__ == "__main__":
    print(verify())
