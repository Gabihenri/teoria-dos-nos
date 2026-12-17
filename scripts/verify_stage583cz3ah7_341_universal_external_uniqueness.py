#!/usr/bin/env python3
"""AH.7.341: universal external uniqueness and private residual witnesses."""


def all_covers(residual, admissible_sets):
    n = len(admissible_sets)
    unions = [0] * (1 << n)
    for mask in range(1, 1 << n):
        bit = mask & -mask
        index = bit.bit_length() - 1
        unions[mask] = unions[mask ^ bit] | admissible_sets[index]
    return tuple(
        mask for mask, union in enumerate(unions)
        if union & residual == residual
    )


def minimal_covers(residual, admissible_sets):
    covers = all_covers(residual, admissible_sets)
    return tuple(
        cover for cover in covers
        if not any(
            other != cover and (other & cover) == other
            for other in covers
        )
    )


def private_witnesses(residual, admissible_sets, designated):
    witnesses = {}
    for index, value in enumerate(admissible_sets):
        if not (designated >> index & 1):
            continue
        other_union = 0
        for other, other_value in enumerate(admissible_sets):
            if other != index:
                other_union |= other_value
        witnesses[index] = residual & value & ~other_union
    return witnesses


def classify(residual, admissible_sets, designated):
    covers = all_covers(residual, admissible_sets)
    witnesses = private_witnesses(residual, admissible_sets, designated)
    designated_is_cover = designated in covers
    unique_all = covers == (designated,)
    admissible_mask = (1 << len(admissible_sets)) - 1
    no_extra_admissible = (admissible_mask ^ designated) == 0
    private_condition = all(value != 0 for value in witnesses.values())
    criterion = (
        designated_is_cover
        and no_extra_admissible
        and private_condition
    )
    return {
        "covers": covers,
        "minimal_covers": minimal_covers(residual, admissible_sets),
        "designated_is_cover": designated_is_cover,
        "unique_external_part_for_every_representation": unique_all,
        "all_admissible_generators_are_designated": no_extra_admissible,
        "private_witnesses": witnesses,
        "every_designated_generator_has_private_witness": private_condition,
        "equivalent_criterion": criterion,
    }


def verify():
    # AH.7.335 residual incidence: B5={7,8}, B6={7,9}.
    ah335 = classify(0b111, (0b011, 0b101), 0b11)
    assert ah335["covers"] == (0b11,)
    assert ah335["unique_external_part_for_every_representation"]
    assert ah335["private_witnesses"] == {0: 0b010, 1: 0b100}
    assert ah335["equivalent_criterion"]

    # AH.7.322 residual incidence: two disjoint singleton sets.
    ah322 = classify(0b11, (0b01, 0b10), 0b11)
    assert ah322["covers"] == (0b11,)
    assert ah322["private_witnesses"] == {0: 0b01, 1: 0b10}
    assert ah322["equivalent_criterion"]

    # AH.7.339: unique inclusion-minimal cover, but not unique all-cover.
    redundant = classify(
        0b1111,
        (0b0011, 0b1100, 0b0101),
        0b011,
    )
    assert redundant["minimal_covers"] == (0b011,)
    assert redundant["covers"] == (0b011, 0b111)
    assert redundant["every_designated_generator_has_private_witness"]
    assert not redundant["unique_external_part_for_every_representation"]
    assert not redundant["all_admissible_generators_are_designated"]

    # AH.7.340: alternative minimal external cover and no private witnesses.
    alternative = classify(
        0b111,
        (0b011, 0b101, 0b111),
        0b011,
    )
    assert alternative["minimal_covers"] == (0b011, 0b100)
    assert not alternative["every_designated_generator_has_private_witness"]
    assert not alternative["unique_external_part_for_every_representation"]

    # Exhaustive finite audit: all 3-set families on a 3-element residual
    # universe, all nonempty residuals and all designated subfamilies.
    checked = 0
    for residual in range(1, 1 << 3):
        for a in range(1 << 3):
            for b in range(1 << 3):
                for c in range(1 << 3):
                    sets = (a, b, c)
                    for designated in range(1 << 3):
                        result = classify(residual, sets, designated)
                        if result["designated_is_cover"]:
                            assert (
                                result["unique_external_part_for_every_representation"]
                                == result["equivalent_criterion"]
                            ), (residual, sets, designated, result)
                            checked += 1

    return {
        "AH.7.335": ah335,
        "AH.7.322": ah322,
        "AH.7.339_redundant_extra_generator": redundant,
        "AH.7.340_alternative_minimal_cover": alternative,
        "exhaustive_cases": checked,
        "theorem": (
            "For a designated external set J that covers residual D, "
            "J is the unique external part of every representation of Z "
            "iff the admissible external index set A_Z equals J and every "
            "j in J has a private element x_j in D covered by B_j alone."
        ),
        "scope": (
            "Exact finite set-cover theorem. The exhaustive audit checks "
            "all three-generator incidence systems on a three-element "
            "residual universe; it supplements, but does not replace, "
            "the general proof recorded in the research diary."
        ),
    }


if __name__ == "__main__":
    print(verify())
