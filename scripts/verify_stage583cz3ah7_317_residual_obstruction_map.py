#!/usr/bin/env python3
"""AH.7.317: residual-obstruction map on an essential exchange graph."""
from itertools import combinations

GENERATORS = (539, 340, 762, 742, 257, 26, 322, 429, 448, 921)
Z = 511
INTERNAL = 370
TOGGLE = 6
EXTERNAL_SLICE = 128
ESSENTIAL = (66, 82, 96, 112, 322, 338)
EDGES = ((66, 82), (66, 322), (82, 338), (96, 112), (322, 338))
COMPONENTS = ((66, 82, 322, 338), (96, 112))
EXPECTED_MISSING = {66: 2, 82: 2, 96: 64, 112: 64, 322: 2, 338: 2}


def union_of(index_mask):
    result = 0
    for i, generator in enumerate(GENERATORS):
        if index_mask & (1 << i):
            result |= generator
    return result


def missing_set(vertex):
    """Elements of Z left uncovered after removing the toggle generator."""
    without_toggle = vertex ^ (1 << TOGGLE)
    return Z & ~(union_of(without_toggle | EXTERNAL_SLICE))


def comparable(a, b):
    return (a & b) == a or (a & b) == b


def verify():
    assert INTERNAL & (1 << TOGGLE)
    assert all((v & (1 << TOGGLE)) for v in ESSENTIAL)
    assert all((v & ~INTERNAL) == 0 for v in ESSENTIAL)

    missing = {v: missing_set(v) for v in ESSENTIAL}
    assert missing == EXPECTED_MISSING
    assert all(value != 0 for value in missing.values())
    assert all((value & ~GENERATORS[TOGGLE]) == 0 for value in missing.values())

    expected_edges = tuple(sorted(
        (a, b) for a, b in combinations(ESSENTIAL, 2)
        if (a ^ b).bit_count() == 1
    ))
    assert expected_edges == EDGES

    # A one-generator exchange changes the uncovered set only by deleting
    # elements covered by the newly inserted generator; hence the two
    # missing sets at the endpoints must be comparable by inclusion.
    edge_comparisons = {}
    for a, b in EDGES:
        ma, mb = missing[a], missing[b]
        assert comparable(ma, mb)
        edge_comparisons[(a, b)] = (ma, mb)

    component_labels = []
    for component in COMPONENTS:
        labels = {missing[v] for v in component}
        assert len(labels) == 1
        component_labels.append(next(iter(labels)))

    # The two distinct labels form an antichain, so no exchange edge can
    # connect their vertex classes.
    assert len(component_labels) == 2
    x, y = component_labels
    assert not comparable(x, y)
    assert x == 2 and y == 64

    return {
        "missing_sets_by_vertex": missing,
        "edge_endpoint_missing_sets": edge_comparisons,
        "component_missing_labels": component_labels,
        "labels_are_incomparable": True,
        "essential_vertex_count": len(ESSENTIAL),
        "edge_count": len(EDGES),
        "component_count": len(COMPONENTS),
    }


if __name__ == "__main__":
    print(verify())
