#!/usr/bin/env python3
"""AH.7.342: sharp seven-label bound under universal external uniqueness."""
from itertools import combinations

GENERATORS = (9, 18, 36, 7, 216, 360, 512, 513, 514, 516)
UNIVERSE = (1 << 10) - 1
I = 15
TOGGLE = 3
J = 48
Y = 63
Z = 511
LOWER_FIBRE_EXPECTED = (7, 15)
UPPER_FIBRE_EXPECTED = tuple(range(55, 64))
ESSENTIAL_EXPECTED = tuple(range(8, 15))
LABELS_EXPECTED = {8: 7, 9: 6, 10: 5, 11: 4, 12: 3, 13: 2, 14: 1}
EDGES_EXPECTED = (
    (8, 9), (8, 10), (8, 12),
    (9, 11), (9, 13), (10, 11),
    (10, 14), (12, 13), (12, 14),
)


def union_of(subset):
    result = 0
    for index, generator in enumerate(GENERATORS):
        if subset >> index & 1:
            result |= generator
    return result


def fibre(target):
    return tuple(
        subset for subset in range(1 << len(GENERATORS))
        if union_of(subset) == target
    )


def elements(mask):
    return tuple(index + 1 for index in range(10) if mask >> index & 1)


def connected(vertices, edges):
    if not vertices:
        return True
    adjacency = {v: set() for v in vertices}
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    seen = {vertices[0]}
    stack = [vertices[0]]
    while stack:
        current = stack.pop()
        for nxt in adjacency[current] - seen:
            seen.add(nxt)
            stack.append(nxt)
    return seen == set(vertices)


def verify():
    assert len(GENERATORS) == 10
    assert len(set(GENERATORS)) == 10
    assert union_of((1 << 10) - 1) == UNIVERSE

    lower_fibre = fibre(Y)
    upper_fibre = fibre(Z)
    assert lower_fibre == LOWER_FIBRE_EXPECTED
    assert upper_fibre == UPPER_FIBRE_EXPECTED

    # All admissible external generators are precisely the designated J.
    outside = ((1 << 10) - 1) ^ I
    admissible = tuple(
        index for index, generator in enumerate(GENERATORS)
        if outside >> index & 1 and generator & ~Z == 0
    )
    assert admissible == (4, 5)
    assert sum(1 << index for index in admissible) == J

    residual = Z & ~union_of(I)
    assert residual == 448
    assert (GENERATORS[4] & residual) == 0b011000000
    assert (GENERATORS[5] & residual) == 0b101000000
    # Residual elements 8 and 9 are private to B5 and B6, respectively.
    private = {}
    for index in admissible:
        others = 0
        for other in admissible:
            if other != index:
                others |= GENERATORS[other]
        private[index] = residual & GENERATORS[index] & ~others
    assert private == {4: 128, 5: 256}

    # Exact internal covers and essential vertices for fixed external J.
    internal_covers = tuple(
        subset for subset in range(1 << 4)
        if union_of(subset | J) == Z
    )
    assert internal_covers == tuple(range(7, 16))
    essential = tuple(
        subset for subset in internal_covers
        if subset & (1 << TOGGLE)
        and (subset ^ (1 << TOGGLE)) not in internal_covers
    )
    assert essential == ESSENTIAL_EXPECTED

    labels = {
        vertex: Z & ~union_of(
            (vertex ^ (1 << TOGGLE)) | J
        )
        for vertex in essential
    }
    assert labels == LABELS_EXPECTED
    toggle_generator = GENERATORS[TOGGLE]
    assert all(label != 0 and label & ~toggle_generator == 0
               for label in labels.values())
    all_nonempty_subsets = {
        subset for subset in range(1, toggle_generator + 1)
        if subset & ~toggle_generator == 0
    }
    assert set(labels.values()) == all_nonempty_subsets
    assert len(set(labels.values())) == (1 << toggle_generator.bit_count()) - 1

    edges = tuple(sorted(
        (a, b) for a, b in combinations(essential, 2)
        if (a ^ b).bit_count() == 1
    ))
    assert edges == EDGES_EXPECTED
    assert connected(essential, edges)

    # Generator-overlap graph remains connected; some pair shares >=2 elements.
    overlap = tuple(
        (a, b) for a, b in combinations(range(10), 2)
        if GENERATORS[a] & GENERATORS[b]
    )
    assert connected(tuple(range(10)), overlap)
    max_intersection = max(
        (GENERATORS[a] & GENERATORS[b]).bit_count()
        for a, b in combinations(range(10), 2)
    )
    assert max_intersection >= 2

    return {
        "lower_fibre": lower_fibre,
        "upper_fibre": upper_fibre,
        "admissible_external_indices_zero_based": admissible,
        "designated_external_mask": J,
        "residual": residual,
        "private_witnesses_one_based": {
            str(index + 1): list(elements(mask))
            for index, mask in private.items()
        },
        "internal_covers": internal_covers,
        "essential_vertices": essential,
        "essential_edges": edges,
        "essential_graph_connected": True,
        "toggle_generator": list(elements(toggle_generator)),
        "residual_labels": {
            str(vertex): list(elements(label))
            for vertex, label in labels.items()
        },
        "distinct_labels": len(set(labels.values())),
        "upper_bound": (1 << toggle_generator.bit_count()) - 1,
        "bound_is_attained": True,
        "all_external_uniqueness_conditions": True,
        "generator_overlap_graph_connected": True,
        "max_pairwise_generator_intersection": max_intersection,
        "conclusion": (
            "The universal bound 2^|B_i|-1 is sharp even with exact "
            "two-member lower fibre, unique external part for every "
            "representation, private witnesses, seven essential vertices, "
            "connected essential graph and connected generator-overlap graph."
        ),
    }


if __name__ == "__main__":
    print(verify())
