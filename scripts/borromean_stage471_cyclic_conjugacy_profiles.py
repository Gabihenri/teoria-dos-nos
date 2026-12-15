#!/usr/bin/env python3
"""Stage 471: cyclic conjugacy invariance and layer-profile sensitivity."""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp

from borromean_stage468_laurent_growth_profile import run_profile
from borromean_stage466_sparse_laurent_dp import sparse_to_sympy

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage470_adversarial_laurent_search.json"


def main():
    source = json.loads(SOURCE.read_text())
    results = []
    for witness in source["cases"]:
        strands = witness["strands"]
        word = tuple((int(g), int(sign)) for g, sign in witness["best_word"])
        base_poly, base_layers = run_profile(strands, word)
        rotations = []
        for shift in range(len(word)):
            rotated = word[shift:] + word[:shift]
            poly, layers = run_profile(strands, rotated)
            equal = sp.expand(sparse_to_sympy(poly) - sparse_to_sympy(base_poly)) == 0
            assert equal, (strands, shift)
            rotations.append({
                "shift": shift,
                "max_live_states": max(x["live_states"] for x in layers),
                "max_support_per_state": max(x["max_support_per_state"] for x in layers),
                "max_total_support_terms": max(x["total_support_terms"] for x in layers),
                "max_coefficient_bits": max(x["max_coefficient_bits"] for x in layers),
                "exact_polynomial_match": equal
            })
        support_values = [x["max_support_per_state"] for x in rotations]
        state_values = [x["max_live_states"] for x in rotations]
        results.append({
            "strands": strands,
            "crossings": len(word),
            "cyclic_rotations_tested": len(rotations),
            "all_rotations_same_exact_closure_bracket": all(x["exact_polynomial_match"] for x in rotations),
            "base_profile": {
                "max_support_per_state": max(x["max_support_per_state"] for x in base_layers),
                "max_live_states": max(x["live_states"] for x in base_layers)
            },
            "rotation_profile_ranges": {
                "max_support_per_state": [min(support_values), max(support_values)],
                "max_live_states": [min(state_values), max(state_values)]
            },
            "rotation_profiles": rotations
        })
    payload = {
        "stage": 471,
        "status": "cyclic_conjugacy_exactness_and_profile_sensitivity_passed",
        "mathematical_basis": "Cyclic permutation uv -> vu is conjugation: vu = u^{-1}(uv)u when u is invertible in the braid group; closures are isotopic by the conjugation move.",
        "cases": results,
        "checks": {
            "all_witnesses_tested": len(results) == 3,
            "all_cyclic_rotations_tested": sum(x["cyclic_rotations_tested"] for x in results) == 72,
            "all_exact_closure_brackets_invariant": all(x["all_rotations_same_exact_closure_bracket"] for x in results)
        },
        "interpretation": [
            "The closure bracket is invariant under cyclic rotations of each braid word, as expected from conjugacy invariance.",
            "Intermediate frontier state counts and Laurent supports can depend on where the word is cut, even though the final closure polynomial is unchanged.",
            "This distinguishes a representation/order effect in the dynamic program from a change in the represented closed braid.",
            "The experiment verifies these explicit witnesses; it is not a proof of the general Markov theorem."
        ],
        "source_certificate": "certificados/borromean_stage470_adversarial_laurent_search.json",
        "verifier": "scripts/borromean_stage471_cyclic_conjugacy_profiles.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    (ROOT / "certificados/borromean_stage471_cyclic_conjugacy_profiles.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    for item in results:
        print(f"n={item['strands']} m={item['crossings']} rotations={item['cyclic_rotations_tested']} "
              f"support_range={item['rotation_profile_ranges']['max_support_per_state']} "
              f"states_range={item['rotation_profile_ranges']['max_live_states']} exact=True")
    print("Stage 471: PASS")


if __name__ == "__main__":
    main()
