#!/usr/bin/env python3
"""AH.7.322 exact certificate: five residual labels in one component, |B_i|=3."""
from itertools import combinations

GENERATORS = (399, 131, 896, 76, 753, 58, 689, 772, 290, 168)
UNIVERSE = 1023
LOWER = 942
UPPER = 1022
INTERNAL = 900
TOGGLE = 2
EXTERNAL_SLICE = 40
LOWER_FIBRE = (896, 900)
UPPER_FIBRE = (44, 172, 300, 428, 556, 680, 684, 812, 936, 940)
COVERS = (4, 132, 260, 388, 516, 640, 644, 772, 896, 900)
ESSENTIAL = (4, 132, 260, 388, 516, 772)
EDGES = (
    (4, 132), (4, 260), (4, 516), (132, 388),
    (260, 388), (260, 772), (516, 772),
)
LABELS = {
    4: 896, 132: 128, 260: 640,
    388: 128, 516: 768, 772: 512,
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
    unions = [union_of(subset) for subset in range(1 << m)]
    for subset, union in enumerate(unions):
        fibres.setdefault(union, []).append(subset)
    assert tuple(fibres[LOWER]) == LOWER_FIBRE
    assert tuple(fibres[UPPER]) == UPPER_FIBRE
    assert LOWER_FIBRE[0] ^ LOWER_FIBRE[1] == (1 << TOGGLE)
    assert LOWER_FIBRE[0] | LOWER_FIBRE[1] == INTERNAL
    assert UPPER & LOWER == LOWER
    assert UPPER & ~LOWER == 80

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
        and unions[subset | EXTERNAL_SLICE] == UPPER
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
        subset: UPPER & ~unions[
            (subset ^ (1 << TOGGLE)) | EXTERNAL_SLICE
        ]
        for subset in essential
    }
    assert labels == LABELS
    assert all(
        label and not (label & ~GENERATORS[TOGGLE])
        for label in labels.values()
    )
    assert len(set(labels.values())) == 5

    edges = tuple(sorted(
        (a, b) for a, b in combinations(essential, 2)
        if (a ^ b).bit_count() == 1
    ))
    assert edges == EDGES
    comps = components(essential, edges)
    assert comps == (ESSENTIAL,)

    # Every edge joins comparable labels under set inclusion.
    for a, b in EDGES:
        left, right = labels[a], labels[b]
        assert (left & right) in (left, right)

    distinct = set(labels.values())
    assert distinct == {128, 512, 640, 768, 896}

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
        "unique_external_slice": elements(EXTERNAL_SLICE),
        "internal_covers": list(COVERS),
        "essential_vertices": list(ESSENTIAL),
        "essential_edges": [list(edge) for edge in EDGES],
        "components": [list(component) for component in comps],
        "residual_labels_as_sets": {
            subset: elements(label) for subset, label in labels.items()
        },
        "distinct_residual_label_count": len(set(labels.values())),
        "every_edge_has_comparable_labels": True,
    }


if __name__ == "__main__":
    print(verify())
