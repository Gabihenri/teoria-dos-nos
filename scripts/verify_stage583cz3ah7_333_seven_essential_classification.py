#!/usr/bin/env python3
"""AH.7.333 exact classification when seven subsets are essential."""
from itertools import permutations, product


def residual_label(incidence, chosen):
    return sum(
        1 << element
        for element, D in enumerate(incidence)
        if (chosen & D) == 0
    )


def classify_seven_essential_case():
    all_incidence = product(range(1, 8), repeat=3)
    cases = []
    distribution = {}
    for incidence in all_incidence:
        labels = {
            K: residual_label(incidence, K)
            for K in range(8)
        }
        covers = tuple(K for K, label in labels.items() if label == 0)
        essential = tuple(K for K, label in labels.items() if label != 0)
        if len(essential) != 7:
            continue
        distinct = len({labels[K] for K in essential})
        cases.append({
            "incidence_masks": list(incidence),
            "covering_subset_masks": list(covers),
            "essential_subset_masks": list(essential),
            "residual_label_masks": [labels[K] for K in essential],
            "distinct_labels": distinct,
        })
        distribution[distinct] = distribution.get(distinct, 0) + 1

    expected = {
        tuple(1 << i for i in p)
        for p in permutations(range(3))
    }
    observed = {tuple(case["incidence_masks"]) for case in cases}
    assert len(cases) == 6
    assert observed == expected
    assert distribution == {7: 6}
    assert all(case["covering_subset_masks"] == [7] for case in cases)
    assert all(case["distinct_labels"] == 7 for case in cases)

    return {
        "all_incidence_assignments_examined": 7 ** 3,
        "assignments_with_seven_essential_subsets": len(cases),
        "exact_incidence_patterns": [
            list(pattern) for pattern in sorted(observed)
        ],
        "distinct_label_distribution": {str(k): v for k, v in distribution.items()},
        "maximum_distinct_labels": 7,
        "all_seven_labels_distinct": True,
        "covering_subset": 7,
        "interpretation": (
            "each residual element belongs to exactly one of the three "
            "non-toggle generators; only the full triple covers"
        ),
    }


if __name__ == "__main__":
    print(classify_seven_essential_case())
