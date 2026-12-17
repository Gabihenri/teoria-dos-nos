#!/usr/bin/env python3
"""AH.7.327 exact incidence-matrix certificate for residual elements."""
import importlib.util
from pathlib import Path

WITNESS = Path(__file__).resolve().parent / "verify_stage583cz3ah7_322_exact_witness.py"
SPEC = importlib.util.spec_from_file_location("ah7322_incidence_base", WITNESS)
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)


def verify_incidence_matrix():
    BASE.verify()
    vertices = BASE.ESSENTIAL
    toggle = BASE.TOGGLE
    internal = BASE.INTERNAL
    external = BASE.EXTERNAL_SLICE
    generators = BASE.GENERATORS
    labels = BASE.LABELS
    residual_elements = BASE.elements(generators[toggle])

    # Matrix rows are essential covers; columns are elements of B_i.
    matrix = tuple(
        tuple(int(bool(labels[v] & (1 << (x - 1))))
              for x in residual_elements)
        for v in vertices
    )
    columns = {
        x: tuple(matrix[row][col] for row in range(len(vertices)))
        for col, x in enumerate(residual_elements)
    }

    # For each x, a residual label contains x precisely when no selected
    # internal generator other than i contains x, provided J avoids x.
    column_certificates = {}
    for x in residual_elements:
        bit = 1 << (x - 1)
        assert not any(generators[j] & bit for j in range(len(generators))
                       if external & (1 << j))
        blockers = tuple(
            j + 1 for j in range(len(generators))
            if j != toggle and (internal & (1 << j))
            and (generators[j] & bit)
        )
        predicted = tuple(
            int(not any(v & (1 << (j - 1)) for j in blockers))
            for v in vertices
        )
        assert predicted == columns[x]
        column_certificates[x] = {
            "blocking_generator_indices_1_based": list(blockers),
            "residual_incidence_vector": list(columns[x]),
            "formula_matches_exact_labels": True,
        }

    row_labels = {
        v: [x for x in residual_elements if labels[v] & (1 << (x - 1))]
        for v in vertices
    }
    distinct_patterns = sorted(set(columns.values()))
    assert matrix == (
        (1, 1, 1),
        (1, 0, 0),
        (1, 0, 1),
        (1, 0, 0),
        (0, 1, 1),
        (0, 0, 1),
    )
    assert len(distinct_patterns) == 3
    assert len({tuple(row) for row in matrix}) == 5

    return {
        "vertex_order": list(vertices),
        "residual_element_order": list(residual_elements),
        "incidence_matrix": [list(row) for row in matrix],
        "column_certificates": column_certificates,
        "row_labels": {str(v): row_labels[v] for v in vertices},
        "distinct_column_patterns": [list(p) for p in distinct_patterns],
        "distinct_row_patterns": len({tuple(row) for row in matrix}),
        "matrix_rank_over_reals": 3,
        "all_columns_reconstructed_from_blocker_sets": True,
        "external_slice_avoids_all_residual_elements": True,
    }


if __name__ == "__main__":
    print(verify_incidence_matrix())
