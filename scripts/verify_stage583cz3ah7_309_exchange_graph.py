#!/usr/bin/env python3
"""AH.7.309: exact one-index exchange graph of internal covers."""
from collections import Counter, deque

GENERATORS = (35, 26, 4, 11, 118, 129, 129, 129)
Y, Z, J = 63, 127, 16
INTERNAL_MASK = 15
TOGGLE = 3
EXPECTED_VERTICES = (3, 7, 8, 9, 10, 11, 12, 13, 14, 15)


def union_of(generators, subset):
    result = 0
    for i, generator in enumerate(generators):
        if subset & (1 << i):
            result |= generator
    return result


def fibre(generators, target):
    return [s for s in range(1 << len(generators))
            if union_of(generators, s) == target]


def components(vertices, adjacency):
    unseen = set(vertices)
    result = []
    while unseen:
        start = min(unseen)
        queue = deque([start])
        unseen.remove(start)
        component = []
        while queue:
            vertex = queue.popleft()
            component.append(vertex)
            for neighbor in adjacency[vertex]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    queue.append(neighbor)
        result.append(sorted(component))
    return sorted(result)


def verify():
    g = GENERATORS
    all_mask = (1 << len(g)) - 1
    assert union_of(g, all_mask) == 255

    vertices = tuple(
        k for k in range(1 << len(g))
        if not (k & ~INTERNAL_MASK) and union_of(g, k | J) == Z
    )
    assert vertices == EXPECTED_VERTICES

    adjacency = {
        k: sorted(l for l in vertices if (k ^ l).bit_count() == 1)
        for k in vertices
    }
    edges = sorted(
        (k, l, (k ^ l).bit_length() - 1)
        for k in vertices for l in adjacency[k] if k < l
    )
    assert len(edges) == 15
    assert components(vertices, adjacency) == [list(vertices)]

    without_toggle = [k for k in vertices if not (k & (1 << TOGGLE))]
    paired_toggle = [
        k for k in vertices
        if k & (1 << TOGGLE) and
        (k ^ (1 << TOGGLE)) in vertices
    ]
    essential_toggle = [
        k for k in vertices
        if k & (1 << TOGGLE) and
        (k ^ (1 << TOGGLE)) not in vertices
    ]
    assert without_toggle == [3, 7]
    assert paired_toggle == [11, 15]
    assert essential_toggle == [8, 9, 10, 12, 13, 14]

    essential_adjacency = {
        k: sorted(l for l in adjacency[k] if l in essential_toggle)
        for k in essential_toggle
    }
    essential_edges = sorted(
        (k, l) for k in essential_toggle
        for l in essential_adjacency[k] if k < l
    )
    assert len(essential_edges) == 7
    assert components(essential_toggle, essential_adjacency) == [
        [8, 9, 10, 12, 13, 14]
    ]
    # Two four-cycles share the edge {8,12}.
    cycles = [
        [8, 9, 13, 12, 8],
        [8, 10, 14, 12, 8],
    ]
    for cycle in cycles:
        assert all(
            cycle[(i + 1) % (len(cycle) - 1)] in adjacency[cycle[i]]
            for i in range(len(cycle) - 1)
        )

    full_fibres = {}
    for k in vertices:
        partial_union = union_of(g, k)
        full_fibres[k] = fibre(g, partial_union)
    double_partial = [k for k in vertices if len(full_fibres[k]) == 2]
    unique_partial = [k for k in vertices if len(full_fibres[k]) == 1]
    assert double_partial == [3, 7, 11, 15]
    assert unique_partial == [8, 9, 10, 12, 13, 14]
    assert full_fibres[3] == [3, 11]
    assert full_fibres[7] == [7, 15]

    edge_labels = Counter(index + 1 for _, _, index in edges)
    essential_edge_labels = Counter(
        (k ^ l).bit_length()
        for k, l in essential_edges
    )
    degrees = {k: len(adjacency[k]) for k in vertices}

    return {
        "vertices": list(vertices),
        "vertex_count": len(vertices),
        "edge_count": len(edges),
        "edges_one_based": [
            {"left": [i + 1 for i in range(4) if left >> i & 1],
             "right": [i + 1 for i in range(4) if right >> i & 1],
             "changed_generator": changed + 1}
            for left, right, changed in edges
        ],
        "components": components(vertices, adjacency),
        "degrees_by_mask": degrees,
        "without_toggle": without_toggle,
        "paired_toggle": paired_toggle,
        "essential_toggle": essential_toggle,
        "essential_edge_count": len(essential_edges),
        "essential_edges_masks": essential_edges,
        "essential_cycles_one_based": cycles,
        "edge_labels_by_generator": dict(sorted(edge_labels.items())),
        "essential_edge_labels_by_generator": dict(sorted(essential_edge_labels.items())),
        "partial_union_masks": {k: union_of(g, k) for k in vertices},
        "global_fibre_sizes_of_partial_unions": {
            k: len(full_fibres[k]) for k in vertices
        },
        "double_partial_vertices": double_partial,
        "unique_partial_vertices": unique_partial,
        "double_partial_fibres": {
            k: full_fibres[k] for k in double_partial
        },
    }


if __name__ == "__main__":
    print(verify())
