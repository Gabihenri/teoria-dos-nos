#!/usr/bin/env python3
"""AH.7.331 exact incidence classification for three residual elements."""
from collections import Counter
from itertools import product


def subsets(mask):
    return tuple(i for i in range(3) if mask & (1 << i))


def classify_incidence_triples():
    configurations = []
    distribution = Counter()
    maximum = 0
    maximizing = []

    # Each residual element must occur in at least one of the three
    # non-toggle internal generators. Its incidence set is a nonempty
    # subset of {1,2,3}; there are exactly 7 choices per element.
    for incidence in product(range(1, 8), repeat=3):
        covers = []
        essential = []
        labels = {}
        for chosen_generators in range(8):
            # The residual label is the set of elements not covered by
            # the selected non-toggle generators.
            label = sum(
                1 << element
                for element, blockers in enumerate(incidence)
                if (chosen_generators & blockers) == 0
            )
            labels[chosen_generators] = label
            if label == 0:
                covers.append(chosen_generators)
            else:
                essential.append(chosen_generators)

        if len(essential) != 6:
            continue

        distinct = len({labels[K] for K in essential})
        distribution[distinct] += 1
        record = {
            "element_incidence_masks": list(incidence),
            "element_incidence_sets": [list(subsets(D)) for D in incidence],
            "covering_generator_subsets": list(covers),
            "essential_generator_subsets": list(essential),
            "residual_labels_by_essential_subset": {
                str(K): labels[K] for K in essential
            },
            "distinct_residual_labels": distinct,
        }
        configurations.append(record)
        if distinct > maximum:
            maximum = distinct
            maximizing = [record]
        elif distinct == maximum and len(maximizing) < 3:
            maximizing.append(record)

    assert len(configurations) == 90
    assert distribution == Counter({3: 36, 4: 18, 5: 36})
    assert maximum == 5
    assert all(len(record["covering_generator_subsets"]) == 2 for record in configurations)

    # Reconstruct the AH.7.322 incidence pattern:
    # residual elements 8,9,10 occur respectively in B10, B8+B9, B8.
    target = (4, 3, 1)  # bit masks for {3}, {1,2}, {1}
    target_record = next(r for r in configurations
                         if tuple(r["element_incidence_masks"]) == target)
    assert target_record["distinct_residual_labels"] == 5

    return {
        "residual_element_count": 3,
        "non_toggle_generator_count": 3,
        "all_incidence_assignments_examined": 7 ** 3,
        "assignments_with_exactly_six_essential_subsets": len(configurations),
        "distinct_label_distribution": {
            str(k): distribution[k] for k in sorted(distribution)
        },
        "maximum_distinct_residual_labels": maximum,
        "six_distinct_labels_possible": maximum == 6,
        "ah7322_incidence_masks": list(target),
        "ah7322_distinct_labels": target_record["distinct_residual_labels"],
        "maximizing_examples": maximizing,
        "scope": (
            "exact incidence model on the three residual elements and three "
            "non-toggle generators, conditioned on exactly six essential "
            "subsets; external-slice uniqueness and full-family realization "
            "are not encoded"
        ),
    }


if __name__ == "__main__":
    print(classify_incidence_triples())
