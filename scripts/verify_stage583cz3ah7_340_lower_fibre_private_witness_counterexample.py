#!/usr/bin/env python3
"""AH.7.340: counterexample to deriving private external witnesses
from a two-member lower fibre and essential internal vertices.
"""
from itertools import combinations

BASE = (
    9,    # B1={1,4}
    18,   # B2={2,5}
    36,   # B3={3,6}
    7,    # B4={1,2,3}
    216,  # B5={4,5,7,8}
    360,  # B6={4,6,7,9}
    448,  # B7={7,8,9}; modified from AH.7.335
    513,  # B8={1,10}
    514,  # B9={2,10}
    516,  # B10={3,10}
)
UNIVERSE = 1023
LOWER = 63
UPPER = 511
INTERNAL = 15
TOGGLE = 3
DESIGNATED_EXTERNAL = 48
LOWER_FIBRE_EXPECTED = (7, 15)
ESSENTIAL_EXPECTED = tuple(range(8, 15))
LABELS_EXPECTED = {8: 7, 9: 6, 10: 5, 11: 4, 12: 3, 13: 2, 14: 1}


def union_of(generators, subset):
    result = 0
    for index, generator in enumerate(generators):
        if subset >> index & 1:
            result |= generator
    return result


def fibre(generators, target):
    return tuple(
        subset for subset in range(1 << len(generators))
        if union_of(generators, subset) == target
    )


def components(vertices, edges):
    adjacency = {v: set() for v in vertices}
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
            current = stack.pop()
            component.append(current)
            for nxt in adjacency[current] & unseen:
                unseen.remove(nxt)
                stack.append(nxt)
        result.append(tuple(sorted(component)))
    return tuple(sorted(result))


def residual_cover_data(generators):
    outside = ((1 << len(generators)) - 1) ^ INTERNAL
    residual = UPPER & ~union_of(generators, INTERNAL)
    admissible = tuple(
        index for index, generator in enumerate(generators)
        if outside >> index & 1 and generator & ~UPPER == 0
    )
    admissible_sets = tuple(generators[index] for index in admissible)
    covers = []
    for local_subset in range(1 << len(admissible)):
        covered = 0
        for local_index, value in enumerate(admissible_sets):
            if local_subset >> local_index & 1:
                covered |= value
        if covered & residual == residual:
            covers.append(local_subset)
    minimal = tuple(
        cover for cover in covers
        if not any(
            other != cover and (other & cover) == other
            for other in covers
        )
    )
    designated_local = sum(
        1 << local_index
        for local_index, global_index in enumerate(admissible)
        if DESIGNATED_EXTERNAL >> global_index & 1
    )
    private = {}
    for local_index, global_index in enumerate(admissible):
        if not (designated_local >> local_index & 1):
            continue
        other_union = 0
        for other, value in enumerate(admissible_sets):
            if other != local_index:
                other_union |= value
        private[global_index] = residual & generators[global_index] & ~other_union
    return {
        "residual": residual,
        "admissible_external_indices_zero_based": admissible,
        "all_residual_covers_local_masks": tuple(covers),
        "minimal_residual_covers_local_masks": minimal,
        "designated_external_local_mask": designated_local,
        "private_witness_masks_by_global_index": private,
    }


def verify():
    assert len(BASE) == 10 and len(set(BASE)) == 10
    assert all(0 < item <= UNIVERSE for item in BASE)
    assert union_of(BASE, (1 << 10) - 1) == UNIVERSE

    lower_fibre = fibre(BASE, LOWER)
    assert lower_fibre == LOWER_FIBRE_EXPECTED

    assert union_of(BASE, INTERNAL) == LOWER
    assert union_of(BASE, INTERNAL ^ (1 << TOGGLE)) == LOWER
    assert BASE[TOGGLE] == 7

    covers = tuple(
        subset for subset in range(1 << 4)
        if union_of(BASE, subset | DESIGNATED_EXTERNAL) == UPPER
    )
    assert covers == tuple(range(7, 16))

    essential = tuple(
        subset for subset in covers
        if subset & (1 << TOGGLE)
        and (subset ^ (1 << TOGGLE)) not in covers
    )
    assert essential == ESSENTIAL_EXPECTED

    labels = {
        subset: UPPER & ~union_of(
            BASE, (subset ^ (1 << TOGGLE)) | DESIGNATED_EXTERNAL
        )
        for subset in essential
    }
    assert labels == LABELS_EXPECTED
    assert set(labels.values()) == set(range(1, 8))

    edges = tuple(sorted(
        (left, right)
        for left, right in combinations(essential, 2)
        if (left ^ right).bit_count() == 1
    ))
    comps = components(essential, edges)
    assert comps == (ESSENTIAL_EXPECTED,)

    overlap_edges = tuple(
        (i, j) for i, j in combinations(range(10), 2)
        if BASE[i] & BASE[j]
    )
    overlap_components = components(range(10), overlap_edges)
    assert overlap_components == (tuple(range(10)),)
    assert max(
        (BASE[i] & BASE[j]).bit_count()
        for i, j in combinations(range(10), 2)
    ) >= 2

    cover_data = residual_cover_data(BASE)
    assert cover_data["residual"] == 448
    assert cover_data["admissible_external_indices_zero_based"] == (4, 5, 6)
    assert cover_data["all_residual_covers_local_masks"] == (3, 4, 5, 6, 7)
    assert cover_data["minimal_residual_covers_local_masks"] == (3, 4)
    assert cover_data["designated_external_local_mask"] == 3
    assert cover_data["private_witness_masks_by_global_index"] == {4: 0, 5: 0}

    # The alternative minimal cover is {B7}; the designated one is {B5,B6}.
    # Both give the same upper union when paired with all internal indices.
    assert union_of(BASE, INTERNAL | DESIGNATED_EXTERNAL) == UPPER
    assert union_of(BASE, INTERNAL | (1 << 6)) == UPPER

    return {
        "generators_as_sets": [
            [i + 1 for i in range(10) if value >> i & 1]
            for value in BASE
        ],
        "changed_generator": "B7: {10} -> {7,8,9}",
        "lower_union": LOWER,
        "lower_fibre": lower_fibre,
        "lower_fibre_is_exactly_two_member": True,
        "designated_internal_cover_masks": list(covers),
        "essential_vertices": list(essential),
        "essential_edges": [list(edge) for edge in edges],
        "essential_component": list(comps[0]),
        "seven_distinct_nonempty_labels": [
            [i + 1 for i in range(3) if value >> i & 1]
            for value in sorted(set(labels.values()))
        ],
        "generator_overlap_graph_connected": True,
        "maximum_pair_intersection_at_least_two": True,
        "upper_union": UPPER,
        "residual": cover_data["residual"],
        "admissible_external_indices_zero_based": list(
            cover_data["admissible_external_indices_zero_based"]
        ),
        "minimal_external_covers_local_masks": list(
            cover_data["minimal_residual_covers_local_masks"]
        ),
        "designated_cover_private_witnesses": {
            str(index + 1): value
            for index, value in cover_data["private_witness_masks_by_global_index"].items()
        },
        "conclusion": (
            "An exact 10-generator, 10-element counterexample: the lower "
            "fibre has exactly two members and the designated internal "
            "essential graph is connected with seven distinct nonempty "
            "labels, but the designated external cover is not the unique "
            "minimal cover and has no private residual witnesses."
        ),
    }


if __name__ == "__main__":
    print(verify())
