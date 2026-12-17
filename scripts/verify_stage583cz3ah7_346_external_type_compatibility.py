#!/usr/bin/env python3
"""AH.7.346: test both external residual incidence types on the AH.7.335 skeleton."""
from itertools import product

BASE = (9, 18, 36, 7, 216, 360, 512, 513, 514, 516)
D = 448
Z = 511
Y = 63
I_MASK = 0b1111
J_MASK = 0b110000
LOWER_EXPECTED = (7, 15)
UPPER_EXPECTED = tuple(range(55, 64))
INTERNAL_EXPECTED = tuple(range(7, 16))
ESSENTIAL_EXPECTED = tuple(range(8, 15))
LABELS_EXPECTED = {8: 7, 9: 6, 10: 5, 11: 4, 12: 3, 13: 2, 14: 1}


def union_of(generators, subset):
    value = 0
    for index, generator in enumerate(generators):
        if subset >> index & 1:
            value |= generator
    return value


def fibre(generators, target):
    return tuple(
        subset for subset in range(1 << len(generators))
        if union_of(generators, subset) == target
    )


def admissible_external(generators):
    return tuple(
        index for index in range(4, len(generators))
        if generators[index] & ~Z == 0
    )


def external_covers(generators, admissible):
    covers = []
    for local_mask in range(1 << len(admissible)):
        union = 0
        selected = []
        for bit, index in enumerate(admissible):
            if local_mask >> bit & 1:
                union |= generators[index]
                selected.append(index)
        if union & D == D:
            covers.append(tuple(selected))
    return tuple(covers)


def candidates():
    # Ordered A,B on the three residual points, each indispensable.
    return tuple(
        (a, b)
        for a, b in product(range(1, 8), repeat=2)
        if (a | b) == 0b111 and (a & ~b) and (b & ~a)
    )


def replace_residual_pair(a, b):
    generators = list(BASE)
    outside_a = BASE[4] & ~D
    outside_b = BASE[5] & ~D
    generators[4] = outside_a | (a << 6)
    generators[5] = outside_b | (b << 6)
    return tuple(generators)


def classify(a, b):
    overlap = a & b
    if overlap:
        return "overlap"
    return "disjoint_partition"


def verify():
    pairs = candidates()
    assert len(pairs) == 12
    results = []
    for a, b in pairs:
        generators = replace_residual_pair(a, b)
        lower = fibre(generators, Y)
        upper = fibre(generators, Z)
        admissible = admissible_external(generators)
        covers = external_covers(generators, admissible)
        assert lower == LOWER_EXPECTED, (a, b, lower)
        assert upper == UPPER_EXPECTED, (a, b, upper)
        assert admissible == (4, 5), (a, b, admissible)
        assert covers == ((4, 5),), (a, b, covers)

        internal = tuple(
            mask for mask in range(1 << 4)
            if union_of(generators, mask | J_MASK) == Z
        )
        assert internal == INTERNAL_EXPECTED
        essential = tuple(
            mask for mask in internal
            if mask & (1 << 3) and
            (mask ^ (1 << 3)) not in internal
        )
        assert essential == ESSENTIAL_EXPECTED

        labels = {
            vertex: Z & ~union_of(
                generators, (vertex ^ (1 << 3)) | J_MASK
            )
            for vertex in essential
        }
        assert labels == LABELS_EXPECTED
        assert len(set(labels.values())) == 7
        assert all(value and value & ~generators[3] == 0
                   for value in labels.values())

        residual_a = generators[4] & D
        residual_b = generators[5] & D
        private_a = residual_a & ~residual_b & D
        private_b = residual_b & ~residual_a & D
        assert residual_a | residual_b == D
        assert private_a and private_b

        results.append({
            "A": a, "B": b,
            "type": classify(a, b),
            "intersection": residual_a & residual_b,
            "private_A": private_a,
            "private_B": private_b,
            "lower_fibre_size": len(lower),
            "upper_fibre_size": len(upper),
            "admissible_external": list(admissible),
            "external_covers": [list(cover) for cover in covers],
            "distinct_labels": len(set(labels.values())),
        })

    overlap = tuple(row for row in results if row["type"] == "overlap")
    disjoint = tuple(row for row in results if row["type"] == "disjoint_partition")
    assert len(overlap) == 6
    assert len(disjoint) == 6
    assert all(row["lower_fibre_size"] == 2 for row in results)
    assert all(row["upper_fibre_size"] == 9 for row in results)

    # Both incidence types retain all the AH.7.335 combinatorial certificates.
    return {
        "tested_ordered_external_pairs": len(results),
        "overlap_type_cases": len(overlap),
        "disjoint_partition_cases": len(disjoint),
        "all_lower_fibres_exactly_two": True,
        "all_upper_fibres_exactly_nine": True,
        "all_external_parts_universally_unique": True,
        "all_cases_have_seven_distinct_nonempty_labels": True,
        "all_cases_preserve_internal_cover_and_essential_graph_vertex_set": True,
        "representative_overlap": overlap[0],
        "representative_disjoint": disjoint[0],
        "conclusion": (
            "On the fixed AH.7.335 generator skeleton, replacing only the "
            "two external generators' restrictions to the three-point "
            "residual by any admissible ordered pair preserves the exact "
            "lower and upper fibres, the unique external part, the internal "
            "cover family, and all seven labels. Both residual incidence "
            "types are therefore compatible with these combinatorial "
            "constraints; the overlap in AH.7.335 is not forced by them."
        ),
        "scope": (
            "Exhaustive 12-case mutation of a fixed set-system skeleton. "
            "This is not a geometric realization theorem: the mutations "
            "need not preserve any additional geometric crossing or "
            "topological constraints not encoded by the set system."
        ),
        "cases": results,
    }


if __name__ == "__main__":
    print(verify())
