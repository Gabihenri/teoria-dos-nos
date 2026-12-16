#!/usr/bin/env python3
"""Stage 583-CA: audit the graded dependency profile induced by Stage 583-BZ."""
from __future__ import annotations
import hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage583bz_triangular_gauge_f5.json"
OUT = ROOT / "certificados/borromean_stage583ca_perfil_graduado_f5.json"
P = 5

def main():
    raw = SOURCE.read_bytes()
    src = json.loads(raw)
    assert src["stage"] == "583-BZ" and src["field"] == "F5"
    assert src["basis_dimension"] == 1579
    assert src["global_gauge_unknowns"] == 791676
    assert src["actual_gauge_operator_block_incidences"]["total"] == 711
    assert src["distinct_gauge_displacement_checks"] == 411

    variables = src["gauge_variables_by_displacement"]
    outputs = src["output_equations_by_displacement"]
    assert sum(variables.values()) == 791676
    assert all(int(k.split(",")[0]) >= 0 and int(k.split(",")[1]) >= 0
               for k in variables)
    assert all(sum(map(int, k.split(","))) > 0 and v > 0
               for k, v in variables.items())

    profile = {}
    for key, count in variables.items():
        dx, dy = map(int, key.split(","))
        q = dx + dy
        z = profile.setdefault(str(q), {
            "degree": q, "gauge_variables": 0,
            "x_scalar_equations": 0, "y_scalar_equations": 0,
            "x_output_blocks": 0, "y_output_blocks": 0,
            "x_operator_block_incidences": 0,
            "y_operator_block_incidences": 0,
        })
        z["gauge_variables"] += count

    equation_total = 0
    incidence_total = 0
    for key, rec in outputs.items():
        dx, dy = map(int, key.split(","))
        q = dx + dy
        assert q > 0
        z = profile.setdefault(str(q), {
            "degree": q, "gauge_variables": 0,
            "x_scalar_equations": 0, "y_scalar_equations": 0,
            "x_output_blocks": 0, "y_output_blocks": 0,
            "x_operator_block_incidences": 0,
            "y_operator_block_incidences": 0,
        })
        for axis in ("x", "y"):
            z[f"{axis}_scalar_equations"] += rec[f"{axis}_scalar_equations"]
            z[f"{axis}_output_blocks"] += rec[f"{axis}_output_blocks"]
            z[f"{axis}_operator_block_incidences"] += rec[f"{axis}_nonzero_block_incidences"]
            equation_total += rec[f"{axis}_scalar_equations"]
            incidence_total += rec[f"{axis}_nonzero_block_incidences"]

    assert equation_total == 1629156
    assert incidence_total == 711
    max_q = max(map(int, profile))
    cumulative = 0
    for q in range(1, max_q + 1):
        z = profile.setdefault(str(q), {
            "degree": q, "gauge_variables": 0,
            "x_scalar_equations": 0, "y_scalar_equations": 0,
            "x_output_blocks": 0, "y_output_blocks": 0,
            "x_operator_block_incidences": 0,
            "y_operator_block_incidences": 0,
        })
        z["eligible_prior_gauge_variables"] = cumulative
        # The strict inequality is the structural conclusion of 583-BZ:
        # degree-q equations can involve only gauge variables of degree < q.
        assert z["eligible_prior_gauge_variables"] == sum(
            v for k, v in variables.items()
            if sum(map(int, k.split(","))) < q)
        cumulative += z["gauge_variables"]

    result = {
        "stage": "583-CA", "field": "F5",
        "source_stage": "583-BZ",
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "basis_dimension": 1579,
        "global_gauge_unknowns": sum(variables.values()),
        "global_scalar_equations": equation_total,
        "actual_operator_gauge_block_incidences": incidence_total,
        "maximum_total_displacement_degree": max_q,
        "degree_profile": [profile[str(q)] for q in range(1, max_q + 1)],
        "interpretation": (
            "The coefficient system admits a finite graded schedule: at degree q, "
            "only gauge variables from strictly smaller total displacement degrees "
            "are eligible. The profile counts the variables available before each "
            "layer and the equations/incidences appearing in that layer."
        ),
        "scope_limit": (
            "This is a dependency and workload profile, not an affine solve, rank "
            "calculation, consistency proof, or dimension of the solution space. "
            "Actual propagation must retain the shared X/Y gauge variables and "
            "compute exact row spaces at each layer."
        ),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True))

if __name__ == "__main__":
    main()
