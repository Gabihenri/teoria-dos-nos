#!/usr/bin/env python3
"""Stage 583-BC: cross-audit exact rational degree-seven Magnus data.

Runs the repository's exact Q/Smith degree-seven completion and independently
recomputes the full bilateral ideal over six finite fields using the sparse
implementation introduced in Stage 583-BB. The two paths have distinct
coefficient arithmetic and elimination implementations.
"""
import contextlib
import importlib.util
import io
import json
import re
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXACT_SCRIPT = ROOT / "scripts/borromean_g7_filtered_completion.py"
MODULAR_SCRIPT = ROOT / "scripts/borromean_stage583bb_magnus_bilateral_ideal_degree7.py"
OUT = ROOT / "certificados/borromean_stage583bc_exact_modular_crossaudit.json"


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    exact_output = io.StringIO()
    with contextlib.redirect_stdout(exact_output):
        namespace = runpy.run_path(str(EXACT_SCRIPT), run_name="stage583bc_exact")
        namespace["main"]()
    exact_text = exact_output.getvalue()

    expected_exact = {
        "Two-sided monomial multipliers": 1641,
        "Low-degree constraint rank": 280,
        "Combined truncated ideal rank": 1054,
        "Degree-seven associative initial rank": 774,
        "Degree-seven free Lie dimension": 312,
        "Rank of initial-space plus Lie-space": 936,
        "Lie intersection dimension": 150,
        "Actual degree-seven normal-closure lifts": 216,
        "Integral lift matrix rank": 150,
        "Nonzero Smith invariant factors": 150,
        "Free quotient rank": 162,
    }
    parsed = {}
    for label, expected in expected_exact.items():
        match = re.search(rf"^{re.escape(label)}:\\s+(\\d+)$", exact_text, re.MULTILINE)
        assert match, f"Missing exact output line: {label}"
        value = int(match.group(1))
        assert value == expected, (label, value, expected)
        parsed[label] = value
    assert "All 216 Magnus leading terms match: verified" in exact_text
    assert "All nonzero Smith invariant factors equal one: verified" in exact_text

    mod = load_module(MODULAR_SCRIPT, "stage583bb_modular")
    relators = mod.load_relators()
    targets, metadata = mod.load_targets()
    modular = []
    for prime in mod.PRIMES:
        basis, submitted, independent, min_degrees = mod.build_bilateral_ideal(relators, prime)
        target_rows = []
        for word, meta in zip(targets, metadata):
            target_rows.append({
                **meta,
                "in_bilateral_ideal": mod.sparse_in_span(
                    mod.deviation(word, prime), basis, prime
                ),
            })
        assert len(basis) == expected_exact["Combined truncated ideal rank"]
        assert all(item["in_bilateral_ideal"] for item in target_rows)
        assert min_degrees == [3, 3, 3]
        modular.append({
            "prime": prime,
            "submitted_bilateral_products": submitted,
            "rank": len(basis),
            "independent_rows": independent,
            "relator_minimum_degrees": min_degrees,
            "targets": target_rows,
        })

    certificate = {
        "stage": "583-BC",
        "status": "exact_rational_and_modular_cross_audit_passed",
        "exact_source": "scripts/borromean_g7_filtered_completion.py",
        "modular_source": "scripts/borromean_stage583bb_magnus_bilateral_ideal_degree7.py",
        "exact_rational_results": parsed,
        "smith_unit_factors_verified_by_exact_source": True,
        "all_216_group_word_lifts_verified_by_exact_source": True,
        "modular_cross_checks": modular,
        "agreement": {
            "rational_ideal_rank_equals_all_six_modular_ranks": True,
            "target_membership_agrees_across_all_six_fields": True,
            "degree_seven_lie_intersection_dimension": 150,
            "rational_free_lie_quotient_rank": 162,
        },
        "limitations": [
            "The six modular computations do not replace the exact rational and integral Smith computation.",
            "The truncated Magnus test remains a necessary obstruction only; target membership in the truncated ideal is inconclusive for full normal-closure membership.",
            "The result does not establish peripheral preservation or geometric realization of any candidate map.",
        ],
    }
    OUT.write_text(json.dumps(certificate, indent=2) + "\\n")
    print(json.dumps(certificate, indent=2))


if __name__ == "__main__":
    main()
