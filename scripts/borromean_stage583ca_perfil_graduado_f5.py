#!/usr/bin/env python3
"""Stage 583-CA: audit whether the 583-BZ certificate supports affine propagation."""
from __future__ import annotations
import hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage583bz_triangular_gauge_f5.json"
OUT = ROOT / "certificados/borromean_stage583ca_auditoria_propagacao_f5.json"

def main():
    raw = SOURCE.read_bytes()
    src = json.loads(raw)
    assert src["stage"] == "583-BZ" and src["field"] == "F5"
    assert src["basis_dimension"] == 1579
    assert src["global_gauge_unknowns"] == 791676
    assert src["scalar_equations"]["total"] == 1629156
    assert src["actual_gauge_operator_block_incidences"]["total"] == 711
    assert src["distinct_gauge_displacement_checks"] == 411

    # The published summary certificate deliberately contains aggregate counts,
    # not coefficient rows or degree-indexed sparse matrices.
    required = [
        "gauge_variables_by_displacement",
        "output_equations_by_displacement",
        "coefficient_rows",
        "shared_XY_variable_column_map",
    ]
    missing = [key for key in required if key not in src]
    assert missing == required

    result = {
        "stage": "583-CA", "field": "F5", "source_stage": "583-BZ",
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "confirmed_aggregate_data": {
            "basis_dimension": src["basis_dimension"],
            "global_gauge_unknowns": src["global_gauge_unknowns"],
            "scalar_equations": src["scalar_equations"],
            "actual_gauge_operator_block_incidences": src["actual_gauge_operator_block_incidences"],
            "distinct_gauge_displacement_checks": src["distinct_gauge_displacement_checks"],
            "output_block_counts": src["output_block_counts"],
        },
        "missing_data_for_exact_affine_propagation": missing,
        "conclusion": (
            "The aggregate certificate confirms the size and structural triangularity "
            "of the system, but does not contain enough coefficient-level data to "
            "propagate affine solution spaces or compute layer ranks."
        ),
        "next_required_export": [
            "degree-indexed gauge-variable identifiers, preserving one shared column identity for X and Y",
            "sparse coefficient rows for every scalar equation, including right-hand sides",
            "source-cell, target-cell, operator (X/Y), and total-displacement metadata for each row",
            "deterministic row and column ordering plus input hashes",
        ],
        "scope_limit": (
            "No rank, consistency, nullity, or affine solution-space claim is made. "
            "The next implementation step is to export the exact sparse coefficient "
            "system from the construction pipeline before attempting elimination."
        ),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True))

if __name__ == "__main__":
    main()
