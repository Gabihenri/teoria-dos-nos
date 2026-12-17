#!/usr/bin/env python3
"""AH.7.345: classify two-generator unique covers of a three-point residual."""
from itertools import product

D = 0b111
AH335 = (0b011, 0b101)


def private_parts(a, b):
    return a & ~b & D, b & ~a & D


def classify_pairs():
    rows = []
    for a, b in product(range(1 << 3), repeat=2):
        if (a | b) != D:
            continue
        pa, pb = private_parts(a, b)
        if pa == 0 or pb == 0:
            continue
        overlap = a & b
        if overlap:
            kind = "overlap"
            assert a.bit_count() == 2 and b.bit_count() == 2
            assert overlap.bit_count() == 1
            assert pa.bit_count() == pb.bit_count() == 1
        else:
            kind = "disjoint_partition"
            assert sorted((a.bit_count(), b.bit_count())) == [1, 2]
            assert pa == a and pb == b
        rows.append((a, b, kind, pa, pb, overlap))
    return tuple(rows)


def verify():
    rows = classify_pairs()
    overlap = tuple(row for row in rows if row[2] == "overlap")
    disjoint = tuple(row for row in rows if row[2] == "disjoint_partition")
    assert len(rows) == 12
    assert len(overlap) == len(disjoint) == 6

    a, b = AH335
    assert (a, b) in tuple((row[0], row[1]) for row in rows)
    ah335 = next(row for row in rows if row[:2] == AH335)
    assert ah335 == (0b011, 0b101, "overlap", 0b010, 0b100, 0b001)

    # Every pair in the classification is the unique two-member cover:
    # the private point of A forces A and the private point of B forces B.
    for x, y, kind, pa, pb, common in rows:
        assert pa != 0 and pb != 0
        assert (x | y) == D

    return {
        "residual_universe": [1, 2, 3],
        "admissible_ordered_pairs": len(rows),
        "overlap_type_count": len(overlap),
        "disjoint_partition_type_count": len(disjoint),
        "AH335_restricted_external_sets": {
            "B5": [1, 2],
            "B6": [1, 3],
            "common_residual": [1],
            "private_B5": [2],
            "private_B6": [3],
        },
        "AH335_type": ah335[2],
        "theorem": (
            "For two designated subsets covering a three-element residual, "
            "universal uniqueness of the two-generator cover is equivalent "
            "to each set having a private residual element. Exactly two "
            "incidence types occur: a disjoint 1+2 partition, or two "
            "2-element sets sharing one point and having distinct private points."
        ),
        "scope": (
            "Complete classification of ordered pairs of subsets of a "
            "three-element residual. It is a finite set-cover result, "
            "not a geometric obstruction for arbitrary families."
        ),
    }


if __name__ == "__main__":
    print(verify())
