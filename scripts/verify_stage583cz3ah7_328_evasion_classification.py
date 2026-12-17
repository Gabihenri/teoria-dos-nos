#!/usr/bin/env python3
"""AH.7.328 exhaustive evasion-vector classification on AH.7.322 vertices."""
import importlib.util
from itertools import combinations, product
from pathlib import Path

WITNESS = Path(__file__).resolve().parent / "verify_stage583cz3ah7_322_exact_witness.py"
SPEC = importlib.util.spec_from_file_location("ah7322_evasion_base", WITNESS)
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)


def verify_evasion_classification():
    BASE.verify()
    vertices = BASE.ESSENTIAL
    toggle = BASE.TOGGLE
    internal_indices = tuple(
        j for j in range(len(BASE.GENERATORS))
        if j != toggle and BASE.INTERNAL & (1 << j)
    )
    assert len(internal_indices) == 3

    # All D subsets of the three available internal blocker indices.
    evasion_vectors = {}
    for size in range(len(internal_indices) + 1):
        for chosen in combinations(internal_indices, size):
            vector = tuple(
                int(not any(K & (1 << j) for j in chosen))
                for K in vertices
            )
            evasion_vectors.setdefault(vector, []).append(
                tuple(j + 1 for j in chosen)
            )
    vectors = tuple(sorted(evasion_vectors))
    assert len(vectors) == 8
    assert len(evasion_vectors) == 8

    actual_blockers = {}
    for x in BASE.elements(BASE.GENERATORS[toggle]):
        actual_blockers[x] = tuple(
            j + 1 for j in range(len(BASE.GENERATORS))
            if j != toggle and BASE.INTERNAL & (1 << j)
            and BASE.GENERATORS[j] & (1 << (x - 1))
        )
    assert actual_blockers == {8: (10,), 9: (8, 9), 10: (8,)}

    actual_columns = tuple(
        tuple(int(bool(BASE.LABELS[K] & (1 << (x - 1)))) for K in vertices)
        for x in BASE.elements(BASE.GENERATORS[toggle])
    )
    actual_rows = tuple(
        tuple(actual_columns[col][row] for col in range(3))
        for row in range(len(vertices))
    )
    assert len(set(actual_rows)) == 5

    max_distinct_rows = 0
    maximizing_assignments = []
    assignment_count = 0
    for columns in product(vectors, repeat=3):
        assignment_count += 1
        rows = tuple(
            tuple(columns[col][row] for col in range(3))
            for row in range(len(vertices))
        )
        distinct = len(set(rows))
        if distinct > max_distinct_rows:
            max_distinct_rows = distinct
            maximizing_assignments = [(columns, rows)]
        elif distinct == max_distinct_rows and len(maximizing_assignments) < 4:
            maximizing_assignments.append((columns, rows))

    assert assignment_count == 512
    assert max_distinct_rows == 6
    assert len(set(actual_rows)) == 5

    return {
        "vertex_order": list(vertices),
        "available_internal_blocker_indices_1_based": [j + 1 for j in internal_indices],
        "all_evasion_vectors": [
            {"blocker_indices_1_based": list(blockers), "vector": list(vector)}
            for vector, blocker_sets in sorted(evasion_vectors.items())
            for blockers in blocker_sets
        ],
        "distinct_evasion_vectors": len(vectors),
        "actual_blocker_sets_by_element": {
            str(x): list(d) for x, d in actual_blockers.items()
        },
        "actual_incidence_matrix": [
            [int(bool(BASE.LABELS[K] & (1 << (x - 1))))
             for x in BASE.elements(BASE.GENERATORS[toggle])]
            for K in vertices
        ],
        "actual_distinct_residual_labels": len(set(actual_rows)),
        "three_column_assignments_examined": assignment_count,
        "maximum_distinct_rows_over_all_assignments": max_distinct_rows,
        "six_distinct_rows_are_combinatorially_possible": max_distinct_rows == 6,
        "fiber_constraints_included": False,
        "maximizing_examples": [
            {
                "blocker_vectors": [list(v) for v in columns],
                "row_patterns": [list(r) for r in rows],
            }
            for columns, rows in maximizing_assignments[:3]
        ],
    }


if __name__ == "__main__":
    print(verify_evasion_classification())
