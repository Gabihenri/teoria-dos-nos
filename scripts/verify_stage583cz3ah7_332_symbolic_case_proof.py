#!/usr/bin/env python3
"""AH.7.332 symbolic case proof for the three-by-three incidence lemma."""
from itertools import product
import importlib.util
from pathlib import Path

# Incidence masks on generators 1,2,3.
ALLOWED_FOR_PAIR_12 = (1, 2, 3, 5, 6, 7)
ESSENTIAL_K = (0, 1, 2, 4, 5, 6)


def residual_label(incidence, chosen):
    return sum(
        1 << element
        for element, D in enumerate(incidence)
        if (chosen & D) == 0
    )


def verify_symbolic_case_classification():
    rows_by_third = {}
    for third in ALLOWED_FOR_PAIR_12:
        incidence = (1, 2, third)
        rows = tuple(residual_label(incidence, K) for K in ESSENTIAL_K)
        rows_by_third[third] = rows

    expected = {
        1: (7, 2, 5, 7, 2, 5),
        2: (7, 6, 1, 7, 6, 1),
        3: (7, 2, 1, 7, 2, 1),
        5: (7, 2, 5, 3, 2, 1),
        6: (7, 6, 1, 3, 2, 1),
        7: (7, 2, 1, 3, 2, 1),
    }
    assert rows_by_third == expected
    counts = {D: len(set(rows)) for D, rows in rows_by_third.items()}
    assert counts == {1: 3, 2: 3, 3: 3, 5: 5, 6: 5, 7: 4}
    assert max(counts.values()) == 5

    # Count all ordered incidence triples for a fixed unique covering pair.
    fixed_pair_count = sum(
        1 for triple in product(ALLOWED_FOR_PAIR_12, repeat=3)
        if 1 in triple and 2 in triple
    )
    assert fixed_pair_count == 30
    assert 3 * fixed_pair_count == 90

    # Cross-check against the independent exhaustive classifier from AH.7.331.
    prior_path = Path(__file__).resolve().parent / "verify_stage583cz3ah7_331_incidence_classification.py"
    spec = importlib.util.spec_from_file_location("ah7331_prior", prior_path)
    prior_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prior_module)
    previous = prior_module.classify_incidence_triples()
    assert previous["assignments_with_exactly_six_essential_subsets"] == 90
    assert previous["maximum_distinct_residual_labels"] == 5

    return {
        "canonical_cover_pair": [1, 2],
        "essential_subset_order": list(ESSENTIAL_K),
        "third_incidence_cases": {
            str(D): {
                "row_labels": list(rows_by_third[D]),
                "distinct_labels": counts[D],
            }
            for D in ALLOWED_FOR_PAIR_12
        },
        "ordered_assignments_per_cover_pair": fixed_pair_count,
        "possible_unique_cover_pairs": 3,
        "total_six_essential_incidence_assignments": 90,
        "maximum_distinct_labels": 5,
        "proof_scope": "three residual elements, three non-toggle generators, exactly six essential subsets",
    }


if __name__ == "__main__":
    print(verify_symbolic_case_classification())
