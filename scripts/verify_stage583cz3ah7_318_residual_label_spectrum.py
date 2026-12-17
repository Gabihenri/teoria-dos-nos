#!/usr/bin/env python3
"""AH.7.318: exact residual-label spectrum for the AH.316 witness."""
from collections import defaultdict
from itertools import combinations

GENERATORS = (539, 340, 762, 742, 257, 26, 322, 429, 448, 921)
UNIVERSE = 1023
Z = 511
INTERNAL = 370
TOGGLE_INDEX = 6
EXTERNAL_SLICE = 128
EXPECTED_COVERS = (
    34, 50, 66, 82, 96, 98, 112, 114, 288,
    290, 304, 306, 322, 338, 352, 354, 368, 370,
)
EXPECTED_ESSENTIAL = (66, 82, 96, 112, 322, 338)
EXPECTED_LABELS = {66: 2, 82: 2, 96: 64, 112: 64, 322: 2, 338: 2}
EXPECTED_COMPONENTS = ((66, 82, 322, 338), (96, 112))


def union_of(mask):
    value = 0
    for i, generator in enumerate(GENERATORS):
        if mask & (1 << i):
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
        root = min(unseen)
        unseen.remove(root)
        stack = [root]
        current = []
        while stack:
            v = stack.pop()
            current.append(v)
            for w in adjacency[v]:
                if w in unseen:
                    unseen.remove(w)
                    stack.append(w)
        result.append(tuple(sorted(current)))
    return tuple(sorted(result))


def verify():
    m = len(GENERATORS)
    assert m == 10
    assert union_of((1 << m) - 1) == UNIVERSE
    assert (Z & ~UNIVERSE) == 0

    # Exact local enumeration: every K subset of I is tested.
    covers = tuple(
        k for k in range(1 << m)
        if (k & ~INTERNAL) == 0
        and union_of(k | EXTERNAL_SLICE) == Z
    )
    assert covers == EXPECTED_COVERS
    cover_set = set(covers)

    essential = tuple(
        k for k in covers
        if (k & (1 << TOGGLE_INDEX))
        and (k ^ (1 << TOGGLE_INDEX)) not in cover_set
    )
    assert essential == EXPECTED_ESSENTIAL

    labels = {
        k: Z & ~union_of((k ^ (1 << TOGGLE_INDEX)) | EXTERNAL_SLICE)
        for k in essential
    }
    assert labels == EXPECTED_LABELS
    assert all(labels.values())
    toggle_generator = GENERATORS[TOGGLE_INDEX]
    assert all((label & ~toggle_generator) == 0 for label in labels.values())

    possible_nonempty_labels = tuple(
        s for s in range(1, 1 << m)
        if (s & ~toggle_generator) == 0
    )
    realized_labels = tuple(sorted(set(labels.values())))
    assert len(possible_nonempty_labels) == 7
    assert realized_labels == (2, 64)

    edges = tuple(sorted(
        (a, b) for a, b in combinations(essential, 2)
        if (a ^ b).bit_count() == 1
    ))
    expected_edges = (
        (66, 82), (66, 322), (82, 338), (96, 112), (322, 338)
    )
    assert edges == expected_edges
    for a, b in edges:
        x, y = labels[a], labels[b]
        assert (x & y) == x or (x & y) == y

    comps = components(essential, edges)
    assert comps == EXPECTED_COMPONENTS
    component_label_sets = tuple(
        tuple(sorted({labels[v] for v in component}))
        for component in comps
    )
    assert component_label_sets == ((2,), (64,))
    assert (2 & 64) != 2 and (2 & 64) != 64

    return {
        "internal_indices_mask": INTERNAL,
        "toggle_generator_mask": toggle_generator,
        "possible_nonempty_residual_labels": len(possible_nonempty_labels),
        "realized_residual_labels": list(realized_labels),
        "cover_count": len(covers),
        "essential_vertices": list(essential),
        "residual_label_by_vertex": labels,
        "edges": [list(edge) for edge in edges],
        "components": [list(component) for component in comps],
        "component_count": len(comps),
        "labels_form_antichain": True,
    }


if __name__ == "__main__":
    print(verify())
