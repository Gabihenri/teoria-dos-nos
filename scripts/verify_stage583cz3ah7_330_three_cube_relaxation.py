#!/usr/bin/env python3
"""AH.7.330 exhaustive relaxation: six essential vertices in the 3-cube."""
from collections import Counter
from itertools import product


def bits(mask):
    return tuple(i for i in range(8) if mask & (1 << i))


def popcount(value):
    return value.bit_count()


def verify_three_cube_relaxation():
    full = (1 << 8) - 1
    pair_count = 0
    valid_pair_count = 0
    assignment_count = 0
    distribution = Counter()
    maximum = 0
    maximizing_examples = []

    for lower_covers in range(1, full + 1):
        for toggle_covers in range(full + 1):
            essential = toggle_covers & ~lower_covers & full
            if popcount(essential) != 6:
                continue
            pair_count += 1

            # A residual element must be blocked by at least one generator
            # in every cover that omits the toggle generator.
            blockers = tuple(
                D for D in range(1, 8)
                if all(
                    not (lower_covers & (1 << K)) or (K & D)
                    for K in range(8)
                )
            )
            if not blockers:
                continue
            valid_pair_count += 1

            essential_vertices = bits(essential)
            for triple in product(blockers, repeat=3):
                assignment_count += 1
                row_patterns = tuple(
                    tuple(int((K & D) == 0) for D in triple)
                    for K in essential_vertices
                )
                distinct = len(set(row_patterns))
                distribution[distinct] += 1
                if distinct > maximum:
                    maximum = distinct
                    maximizing_examples = [{
                        "lower_cover_masks": lower_covers,
                        "toggle_cover_masks": toggle_covers,
                        "essential_vertices": list(essential_vertices),
                        "admissible_blocker_masks": list(blockers),
                        "blocker_triple": list(triple),
                        "row_patterns": [list(row) for row in row_patterns],
                    }]
                elif distinct == maximum and len(maximizing_examples) < 3:
                    maximizing_examples.append({
                        "lower_cover_masks": lower_covers,
                        "toggle_cover_masks": toggle_covers,
                        "essential_vertices": list(essential_vertices),
                        "admissible_blocker_masks": list(blockers),
                        "blocker_triple": list(triple),
                        "row_patterns": [list(row) for row in row_patterns],
                    })

    assert pair_count == 224
    assert valid_pair_count == 182
    assert assignment_count == 23378
    assert maximum == 6
    assert distribution == Counter({
        1: 14, 2: 1416, 3: 8712, 4: 9264, 5: 3600, 6: 372
    })

    # A compact six-label counterexample to the relaxed implication.
    F0 = 1 << 3
    F1 = sum(1 << K for K in (0, 1, 2, 4, 5, 7))
    E = F1 & ~F0 & full
    D_triple = (1, 2, 6)
    assert bits(E) == (0, 1, 2, 4, 5, 7)
    assert all((3 & D) != 0 for D in D_triple)
    example_rows = tuple(
        tuple(int((K & D) == 0) for D in D_triple)
        for K in bits(E)
    )
    assert len(set(example_rows)) == 6

    return {
        "cube_dimension": 3,
        "vertices_in_cube": 8,
        "nonempty_lower_cover_families_and_toggle_families_with_six_essentials": pair_count,
        "pairs_with_at_least_one_admissible_blocker": valid_pair_count,
        "ordered_three_element_blocker_assignments": assignment_count,
        "distinct_label_count_distribution": {
            str(k): distribution[k] for k in sorted(distribution)
        },
        "maximum_distinct_labels": maximum,
        "six_labels_possible_in_relaxation": maximum == 6,
        "explicit_relaxed_counterexample": {
            "lower_cover_family_vertices": list(bits(F0)),
            "toggle_cover_family_vertices": list(bits(F1)),
            "essential_vertices": list(bits(E)),
            "blocker_triple": list(D_triple),
            "row_patterns": [list(row) for row in example_rows],
        },
        "maximizing_examples": maximizing_examples,
        "scope": "abstract 3-cube cover-family relaxation; no generator-set realization or unique external-slice constraint",
    }


if __name__ == "__main__":
    print(verify_three_cube_relaxation())
