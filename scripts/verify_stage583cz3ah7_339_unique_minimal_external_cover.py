#!/usr/bin/env python3
"""AH.7.339: distinguish unique covers from unique minimal covers."""
from itertools import combinations


def covers_of_residual(residual, admissible_sets):
    """Return every index-subset whose union covers residual."""
    n = len(admissible_sets)
    covers = []
    unions = [0] * (1 << n)
    for mask in range(1, 1 << n):
        bit = mask & -mask
        index = bit.bit_length() - 1
        unions[mask] = unions[mask ^ bit] | admissible_sets[index]
    for mask, union in enumerate(unions):
        if union & residual == residual:
            covers.append(mask)
    return tuple(covers)


def minimal_covers(residual, admissible_sets):
    covers = covers_of_residual(residual, admissible_sets)
    return tuple(
        cover for cover in covers
        if not any(
            other != cover and (other & cover) == other
            for other in covers
        )
    )


def private_witnesses(residual, admissible_sets, designated):
    """For each designated index, find residual elements covered by it alone."""
    witnesses = {}
    for index in range(len(admissible_sets)):
        if not (designated >> index & 1):
            continue
        other_union = 0
        for other, value in enumerate(admissible_sets):
            if other != index:
                other_union |= value
        private = residual & admissible_sets[index] & ~other_union
        witnesses[index] = private
    return witnesses


def classify(residual, admissible_sets, designated):
    all_covers = covers_of_residual(residual, admissible_sets)
    mins = minimal_covers(residual, admissible_sets)
    witnesses = private_witnesses(residual, admissible_sets, designated)
    designated_is_cover = designated in all_covers
    unique_all = all_covers == (designated,)
    unique_minimal = mins == (designated,)
    witness_condition = (
        designated_is_cover
        and all(value != 0 for value in witnesses.values())
    )
    return {
        "all_covers": all_covers,
        "minimal_covers": mins,
        "designated_is_cover": designated_is_cover,
        "unique_all_covers": unique_all,
        "unique_minimal_cover": unique_minimal,
        "private_witnesses": witnesses,
        "private_witness_condition": witness_condition,
    }


def verify():
    # Bit positions represent residual elements a,b,c,d.
    residual = 0b1111

    # AH.7.335: two admissible external sets, both required.
    ah335 = classify(
        0b111,
        (0b011, 0b101),
        0b11,
    )
    assert ah335["all_covers"] == (0b11,)
    assert ah335["minimal_covers"] == (0b11,)
    assert ah335["private_witnesses"] == {0: 0b010, 1: 0b100}
    assert ah335["unique_all_covers"] and ah335["unique_minimal_cover"]

    # AH.7.322 has the same two-set residual incidence pattern.
    ah322 = classify(
        0b11,
        (0b01, 0b10),
        0b11,
    )
    assert ah322["all_covers"] == (0b11,)
    assert ah322["private_witnesses"] == {0: 0b01, 1: 0b10}
    assert ah322["unique_all_covers"] and ah322["unique_minimal_cover"]

    # An extra admissible set makes all-covers uniqueness impossible,
    # but it does not destroy uniqueness of the minimal cover.
    redundant_extra = classify(
        residual,
        (0b0011, 0b1100, 0b0101),
        0b011,
    )
    assert redundant_extra["all_covers"] == (0b011, 0b111)
    assert redundant_extra["minimal_covers"] == (0b011,)
    assert not redundant_extra["unique_all_covers"]
    assert redundant_extra["unique_minimal_cover"]
    assert redundant_extra["private_witness_condition"]

    # If the extra set can replace a designated generator, minimal
    # uniqueness also fails and the private-witness test detects it.
    alternative = classify(
        0b111,
        (0b011, 0b110, 0b101),
        0b011,
    )
    assert alternative["designated_is_cover"]
    assert not alternative["unique_minimal_cover"]
    assert not alternative["private_witness_condition"]

    # Exhaustively check the private-witness characterization for every
    # nonempty residual on a 3-element universe and every 3-set family.
    checked = 0
    for residual_mask in range(1, 1 << 3):
        for a in range(1 << 3):
            for b in range(1 << 3):
                for c in range(1 << 3):
                    sets = (a, b, c)
                    for designated in range(1 << 3):
                        result = classify(residual_mask, sets, designated)
                        if result["designated_is_cover"]:
                            assert (
                                result["unique_minimal_cover"]
                                == result["private_witness_condition"]
                            ), (residual_mask, sets, designated, result)
                            checked += 1

    return {
        "AH.7.335": ah335,
        "AH.7.322": ah322,
        "redundant_extra_generator": redundant_extra,
        "alternative_minimal_cover": alternative,
        "exhaustive_private_witness_cases": checked,
        "theorem": (
            "For a designated cover J, J is the unique inclusion-minimal "
            "cover of D iff every j in J has a residual element belonging "
            "to B_j and to no other admissible external generator."
        ),
        "scope": (
            "Exact finite-set-cover characterization. The AH.7.322 and "
            "AH.7.335 bit patterns encode their residual incidence only; "
            "the separate AH.338 verifier checks the full original families."
        ),
    }


if __name__ == "__main__":
    print(verify())
