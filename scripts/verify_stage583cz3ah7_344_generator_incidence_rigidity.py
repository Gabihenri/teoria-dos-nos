#!/usr/bin/env python3
"""AH.7.344: translate seven-label cube rigidity into generator incidences."""
from itertools import combinations

GENERATORS = (9, 18, 36, 7, 216, 360, 512, 513, 514, 516)
TOGGLE = 3
LOWER_BASE = 7
LOWER_FIBRE = (7, 15)
EXPECTED_INTERSECTIONS = (1, 2, 4)
EXPECTED_PRIVATE_OUTSIDE_TOGGLE = (8, 16, 32)


def union_of(indices):
    result = 0
    for index, generator in enumerate(GENERATORS):
        if indices >> index & 1:
            result |= generator
    return result


def elements(mask):
    return tuple(i + 1 for i in range(10) if mask >> i & 1)


def verify():
    toggle = GENERATORS[TOGGLE]
    base_indices = (0, 1, 2)
    base_union = union_of(LOWER_BASE)

    intersections = tuple(GENERATORS[j] & toggle for j in base_indices)
    assert intersections == EXPECTED_INTERSECTIONS
    assert all(value.bit_count() == 1 for value in intersections)
    assert (intersections[0] | intersections[1] | intersections[2]) == toggle
    assert all(not (intersections[a] & intersections[b])
               for a, b in combinations(range(3), 2))

    private = []
    for index in base_indices:
        others = LOWER_BASE & ~(1 << index)
        private.append(GENERATORS[index] & ~union_of(others) & ((1 << 10) - 1))
    private = tuple(private)
    private_outside_toggle = tuple(value & ~toggle for value in private)
    assert private_outside_toggle == EXPECTED_PRIVATE_OUTSIDE_TOGGLE
    assert all(value != 0 for value in private_outside_toggle)
    assert all(not (private[a] & private[b])
               for a, b in combinations(range(3), 2))
    assert all(not (value & toggle) for value in private)

    # Exact lower fibre: the three base generators are indispensable;
    # adding the toggle alone gives the second and only second representation.
    fibres = tuple(
        subset for subset in range(1 << len(GENERATORS))
        if union_of(subset) == base_union
    )
    assert fibres == LOWER_FIBRE

    # The seven-label rigidity pattern induces a bijection between the
    # three toggle elements and the three internal base generators.
    incidence = tuple(
        tuple(bool(GENERATORS[j] & (1 << x)) for j in base_indices)
        for x in range(10) if toggle & (1 << x)
    )
    assert incidence == (
        (True, False, False),
        (False, True, False),
        (False, False, True),
    )

    return {
        "toggle_generator": list(elements(toggle)),
        "internal_base_generators": [list(elements(GENERATORS[j])) for j in base_indices],
        "toggle_intersections": [list(elements(value)) for value in intersections],
        "toggle_intersections_partition": True,
        "lower_fibre_private_witnesses": [list(elements(value)) for value in private_outside_toggle],
        "private_witnesses_outside_toggle": True,
        "exact_lower_fibre": list(fibres),
        "incidence_matrix_rows_toggle_elements_columns_base_generators": [
            list(row) for row in incidence
        ],
        "conclusion": (
            "For this seven-label witness, each toggle element belongs to "
            "exactly one of the three lower-base generators; their "
            "intersections with the toggle form a singleton partition. "
            "The exact two-member lower fibre independently certifies "
            "three private witnesses for the base generators."
        ),
        "scope": (
            "Exact incidence certificate for AH.7.335, plus the general "
            "conditional implication supplied by AH.7.343's three-blocker "
            "model. It does not prove that every geometric realization "
            "admits that model."
        ),
    }


if __name__ == "__main__":
    print(verify())
