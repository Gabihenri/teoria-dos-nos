#!/usr/bin/env python3
"""AH.7.329 exact finite obstruction from the AH.7.322 fibre constraints."""
import importlib.util
from collections import Counter
from itertools import product
from pathlib import Path

WITNESS = Path(__file__).resolve().parent / "verify_stage583cz3ah7_322_exact_witness.py"
SPEC = importlib.util.spec_from_file_location("ah7322_fibre_base", WITNESS)
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)


def verify_fibre_constrained_evasion():
    BASE.verify()
    toggle = BASE.TOGGLE
    residual = BASE.elements(BASE.GENERATORS[toggle])
    internal_indices = tuple(
        j for j in range(len(BASE.GENERATORS))
        if j != toggle and BASE.INTERNAL & (1 << j)
    )
    assert tuple(j + 1 for j in internal_indices) == (8, 9, 10)

    # Essential covers, after removing the redundant toggle generator.
    essential_subsets = tuple(K ^ (1 << toggle) for K in BASE.ESSENTIAL)
    expected_subsets = (
        0,
        1 << 7,
        1 << 8,
        (1 << 7) | (1 << 8),
        1 << 9,
        (1 << 8) | (1 << 9),
    )
    assert essential_subsets == expected_subsets

    # The lower fibre has exactly two representations, differing by toggle.
    # Hence every x in B_toggle must be covered by at least one of B8,B9,B10.
    assert len(BASE.LOWER_FIBRE) == 2
    assert BASE.LOWER_FIBRE[0] ^ BASE.LOWER_FIBRE[1] == (1 << toggle)
    assert BASE.LOWER_FIBRE[0] | BASE.LOWER_FIBRE[1] == BASE.INTERNAL

    # The internal cover {B8,B10} already reaches the upper union.
    # Thus every x in B_toggle must belong to B8 or B10.
    blocker_pair = (1 << 7) | (1 << 9)
    assert blocker_pair in BASE.COVERS

    allowed_blockers = tuple(
        subset for subset in range(1, 1 << len(internal_indices))
        if subset & ((1 << 0) | (1 << 2))
    )
    # Re-express subsets as human generator indices for the certificate.
    allowed_sets = tuple(sorted(
        (
            tuple(internal_indices[k] + 1 for k in range(3) if subset & (1 << k))
            for subset in allowed_blockers
        ),
        key=lambda D: (len(D), D),
    ))
    expected_allowed = (
        (8,), (10,), (8, 9), (8, 10), (9, 10), (8, 9, 10)
    )
    assert allowed_sets == expected_allowed
    assert len(allowed_sets) == 6

    # Translate each essential K into its selected blocker-generator indices.
    selected_sets = tuple(
        tuple(j + 1 for j in internal_indices if K & (1 << j))
        for K in essential_subsets
    )
    assert selected_sets == (
        (), (8,), (9,), (8, 9), (10,), (9, 10)
    )

    distribution = Counter()
    maximum = 0
    maximizing = []
    assignments = 0
    for blockers in product(allowed_sets, repeat=len(residual)):
        assignments += 1
        rows = tuple(
            tuple(int(not (set(selected) & set(D))) for D in blockers)
            for selected in selected_sets
        )
        distinct = len(set(rows))
        distribution[distinct] += 1
        if distinct > maximum:
            maximum = distinct
            maximizing = [(blockers, rows)]
        elif distinct == maximum and len(maximizing) < 3:
            maximizing.append((blockers, rows))

    assert assignments == 216
    assert maximum == 5
    assert distribution == Counter({2: 6, 3: 66, 4: 90, 5: 54})

    actual_blockers = {}
    for x in residual:
        actual_blockers[x] = tuple(
            j + 1 for j in internal_indices
            if BASE.GENERATORS[j] & (1 << (x - 1))
        )
    assert actual_blockers == {8: (10,), 9: (8, 9), 10: (8,)}

    actual_rows = tuple(
        tuple(int(not (set(selected) & set(actual_blockers[x])))
              for x in residual)
        for selected in selected_sets
    )
    assert len(set(actual_rows)) == 5

    return {
        "residual_elements": list(residual),
        "essential_selected_internal_sets": [list(s) for s in selected_sets],
        "lower_fibre_forces_nonempty_blockers": True,
        "cover_640_forces_intersection_with_8_or_10": True,
        "admissible_blocker_sets": [list(s) for s in allowed_sets],
        "admissible_blocker_set_count": len(allowed_sets),
        "ordered_three_element_assignments_examined": assignments,
        "distinct_label_count_distribution": {
            str(k): distribution[k] for k in sorted(distribution)
        },
        "maximum_distinct_labels": maximum,
        "actual_blockers": {str(x): list(d) for x, d in actual_blockers.items()},
        "actual_witness_distinct_labels": len(set(actual_rows)),
        "maximizing_examples": [
            {
                "blockers": [list(d) for d in ds],
                "row_patterns": [list(r) for r in rows],
            }
            for ds, rows in maximizing
        ],
        "scope": "fixed AH.7.322 six-cover skeleton and its certified fibre constraints",
    }


if __name__ == "__main__":
    print(verify_fibre_constrained_evasion())
