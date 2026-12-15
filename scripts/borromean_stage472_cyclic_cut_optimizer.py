#!/usr/bin/env python3
"""Stage 472: optimize cyclic cut for the frontier DP without changing closure bracket."""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp

from borromean_stage468_laurent_growth_profile import run_profile
from borromean_stage466_sparse_laurent_dp import sparse_to_sympy

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage470_adversarial_laurent_search.json"


def objective(layers):
    return (
        max(x["total_support_terms"] for x in layers),
        max(x["max_support_per_state"] for x in layers),
        max(x["max_coefficient_bits"] for x in layers),
        max(x["live_states"] for x in layers)
    )


def main():
    source = json.loads(SOURCE.read_text())
    results = []
    for witness in source["cases"]:
        strands = witness["strands"]
        word = tuple((int(g), int(sign)) for g, sign in witness["best_word"])
        base_poly, base_layers = run_profile(strands, word)
        candidates = []
        for shift in range(len(word)):
            rotated = word[shift:] + word[:shift]
            poly, layers = run_profile(strands, rotated)
            assert sp.expand(sparse_to_sympy(poly) - sparse_to_sympy(base_poly)) == 0
            candidates.append({
                "shift": shift,
                "objective": list(objective(layers)),
                "max_support_per_state": max(x["max_support_per_state"] for x in layers),
                "max_total_support_terms": max(x["total_support_terms"] for x in layers),
                "max_coefficient_bits": max(x["max_coefficient_bits"] for x in layers),
                "max_live_states": max(x["live_states"] for x in layers)
            })
        best = min(candidates, key=lambda x: (tuple(x["objective"]), x["shift"]))
        base = {
            "shift": 0,
            "objective": list(objective(base_layers)),
            "max_support_per_state": max(x["max_support_per_state"] for x in base_layers),
            "max_total_support_terms": max(x["total_support_terms"] for x in base_layers),
            "max_coefficient_bits": max(x["max_coefficient_bits"] for x in base_layers),
            "max_live_states": max(x["live_states"] for x in base_layers)
        }
        results.append({
            "strands": strands,
            "crossings": len(word),
            "cuts_evaluated": len(candidates),
            "original_cut": base,
            "optimized_cut": best,
            "all_cuts_same_exact_closure_bracket": True,
            "candidate_profiles": candidates
        })
    payload = {
        "stage": 472,
        "status": "cyclic_cut_optimizer_exactness_passed",
        "objective_order": ["peak_total_support_terms", "peak_support_per_state",
                            "peak_coefficient_bits", "peak_live_states", "smallest_shift_tiebreak"],
        "cases": results,
        "checks": {
            "all_three_witnesses_optimized": len(results) == 3,
            "all_72_cuts_evaluated": sum(x["cuts_evaluated"] for x in results) == 72,
            "all_rotated_polynomials_equal_original": all(x["all_cuts_same_exact_closure_bracket"] for x in results),
            "optimized_objective_no_worse_than_original": all(
                tuple(x["optimized_cut"]["objective"]) <= tuple(x["original_cut"]["objective"])
                for x in results
            )
        },
        "interpretation": [
            "The optimizer selects a cyclic cut that minimizes measured peak intermediate Laurent workload among all cuts of each stored word.",
            "The final closure bracket is exactly unchanged because every candidate is a cyclic conjugate.",
            "This is an exhaustive optimization over cyclic cuts of three witnesses, not over all braid representatives or all equivalent diagrams.",
            "The result supports a preprocessing heuristic for the frontier DP, not a new knot invariant."
        ],
        "source_certificate": "certificados/borromean_stage470_adversarial_laurent_search.json",
        "verifier": "scripts/borromean_stage472_cyclic_cut_optimizer.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    (ROOT / "certificados/borromean_stage472_cyclic_cut_optimizer.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    for item in results:
        print(f"n={item['strands']} m={item['crossings']} "
              f"original={item['original_cut']['objective']} "
              f"optimized={item['optimized_cut']['objective']} "
              f"shift={item['optimized_cut']['shift']} exact=True")
    print("Stage 472: PASS")


if __name__ == "__main__":
    main()
