#!/usr/bin/env python3
"""AH.7.321 exact certificate: four residual labels in one component, |B_i|=3."""
from itertools import combinations

GENERATORS = (262, 580, 1014, 728, 721, 134, 531, 422, 268, 469)
UNIVERSE = 1023
LOWER = 974
UPPER = 990
INTERNAL = 291
TOGGLE = 0
EXTERNAL_SLICE = 8
LOWER_FIBRE = (290, 291)
UPPER_FIBRE = (9, 11, 41, 43, 265, 267, 296, 297, 298, 299)
COVERS = (1, 3, 33, 35, 257, 259, 288, 289, 290, 291)
ESSENTIAL = (1, 3, 33, 35, 257, 259)
EDGES = (
    (1, 3), (1, 33), (1, 257), (3, 35),
    (3, 259), (33, 35), (257, 259),
)
LABELS = {
    1: 262,  3: 258, 33: 256,
    35: 256, 257: 2, 259: 2,
}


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
        component = []
        while stack:
            v = stack.pop()
            component.append(v)
            for w in adjacency[v]:
                if w in unseen:
                    unseen.remove(w)
                    stack.append(w)
        result.append(tuple(sorted(component)))
    return tuple(sorted(result))


def elements(mask):
    return tuple(i + 1 for i in range(len(GENERATORS)) if mask & (1 << i))


def verify():
    m = len(GENERATORS)
    assert m == 10
    assert all(0 < generator <= UNIVERSE for generator in GENERATORS)
    assert union_of((1 << m) - 1) == UNIVERSE
    assert GENERATORS[TOGGLE].bit_count() == 3

    overlap_edges = tuple(
        (i, j) for i, j in combinations(range(m), 2)
        if GENERATORS[i] & GENERATORS[j]
    )
    assert len(components(range(m), overlap_edges)) == 1
    assert any(
        (GENERATORS[i] & GENERATORS[j]).bit_count() >= 2
        for i, j in combinations(range(m), 2)
    )

    fibres = {}
    for subset in range(1 << m):
        fibres.setdefault(union_of(subset), []).append(subset)
    assert tuple(fibres[LOWER]) == LOWER_FIBRE
    assert tuple(fibres[UPPER]) == UPPER_FIBRE
    assert LOWER_FIBRE[0] ^ LOWER_FIBRE[1] == (1 << TOGGLE)
    assert LOWER_FIBRE[0] | LOWER_FIBRE[1] == INTERNAL
    assert UPPER & LOWER == LOWER
    assert UPPER & ~LOWER == 16

    external_indices = [
        i for i in range(m) if not (INTERNAL >> i) & 1
    ]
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
        subset for subset in range(1 << m)
        if not (subset & ~INTERNAL)
        and union_of(subset | EXTERNAL_SLICE) == UPPER
    )
    assert covers == COVERS
    cover_set = set(covers)
    essential = tuple(
        subset for subset in covers
        if subset & (1 << TOGGLE)
        and (subset ^ (1 << TOGGLE)) not in cover_set
    )
    assert essential == ESSENTIAL

    labels = {
        subset: UPPER & ~union_of(
            (subset ^ (1 << TOGGLE)) | EXTERNAL_SLICE
        )
        for subset in essential
    }
    assert labels == LABELS
    assert all(
        label and not (label & ~GENERATORS[TOGGLE])
        for label in labels.values()
    )
    assert len(set(labels.values())) == 4

    edges = tuple(sorted(
        (a, b) for a, b in combinations(essential, 2)
        if (a ^ b).bit_count() == 1
    ))
    assert edges == EDGES
    comps = components(essential, edges)
    assert comps == (ESSENTIAL,)

    # The four distinct labels form a strict inclusion chain:
    # {2} < {9} < {2,9} < {2,3,9}.
    distinct = sorted(set(labels.values()), key=lambda x: (x.bit_count(), x))
    assert distinct == (2, 256, 258, 262)
    assert all(
        (distinct[i] & distinct[i + 1]) == distinct[i]
        and distinct[i] != distinct[i + 1]
        for i in range(len(distinct) - 1)
    )

    return {
        "generators_as_sets": [elements(g) for g in GENERATORS],
        "universe": elements(UNIVERSE),
        "lower_union": elements(LOWER),
        "lower_fibre": list(LOWER_FIBRE),
        "upper_union": elements(UPPER),
        "upper_fibre": list(UPPER_FIBRE),
        "internal_mask": INTERNAL,
        "toggle_index_zero_based": TOGGLE,
        "redundant_generator": elements(GENERATORS[TOGGLE]),
        "unique_external_slice": EXTERNAL_SLICE,
        "internal_covers": list(COVERS),
        "essential_vertices": list(ESSENTIAL),
        "essential_edges": [list(edge) for edge in EDGES],
        "components": [list(component) for component in comps],
        "residual_labels_as_sets": {
            subset: elements(label) for subset, label in labels.items()
        },
        "distinct_residual_label_count": len(set(labels.values())),
        "all_labels_form_strict_chain": True,
    }


if __name__ == "__main__":
    print(verify())
