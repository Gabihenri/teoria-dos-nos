#!/usr/bin/env python3
"""Stage 473: short braid-conjugation search for lower frontier-DP workload."""
from __future__ import annotations
import itertools
import json
from pathlib import Path
import sympy as sp

from borromean_stage468_laurent_growth_profile import run_profile
from borromean_stage466_sparse_laurent_dp import sparse_to_sympy

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage470_adversarial_laurent_search.json"


def inverse(word):
    return tuple((g, -s) for g, s in reversed(word))


def objective(layers):
    return (
        max(x["total_support_terms"] for x in layers),
        max(x["max_support_per_state"] for x in layers),
        max(x["max_coefficient_bits"] for x in layers),
        max(x["live_states"] for x in layers)
    )


def conjugators(strands):
    alphabet = [(g, s) for g in range(strands - 1) for s in (-1, 1)]
    yield ()
    yield from ((x,) for x in alphabet)
    yield from itertools.product(alphabet, repeat=2)


def main():
    source = json.loads(SOURCE.read_text())
    results = []
    for witness in source["cases"]:
        strands = witness["strands"]
        base = tuple((int(g), int(s)) for g, s in witness["best_word"])
        base_poly, base_layers = run_profile(strands, base)
        base_obj = objective(base_layers)
        candidates = []
        for conjugator in conjugators(strands):
            candidate = tuple(conjugator) + base + inverse(tuple(conjugator))
            poly, layers = run_profile(strands, candidate)
            exact = sp.expand(sparse_to_sympy(poly) - sparse_to_sympy(base_poly)) == 0
            assert exact, (strands, conjugator)
            candidates.append({
                "conjugator": [[g, s] for g, s in conjugator],
                "word_length": len(candidate),
                "objective": list(objective(layers)),
                "max_support_per_state": max(x["max_support_per_state"] for x in layers),
                "max_total_support_terms": max(x["total_support_terms"] for x in layers),
                "max_coefficient_bits": max(x["max_coefficient_bits"] for x in layers),
                "max_live_states": max(x["live_states"] for x in layers),
                "exact_closure_bracket_match": exact
            })
        best = min(candidates, key=lambda x: (tuple(x["objective"]), x["word_length"], x["conjugator"]))
        results.append({
            "strands": strands,
            "base_crossings": len(base),
            "conjugators_tested": len(candidates),
            "base_objective": list(base_obj),
            "best_candidate": best,
            "all_candidates_preserve_exact_closure_bracket": all(x["exact_closure_bracket_match"] for x in candidates),
            "candidates": candidates
        })
    payload = {
        "stage": 473,
        "status": "short_braid_conjugation_search_exactness_passed",
        "objective_order": ["peak_total_support_terms", "peak_support_per_state",
                            "peak_coefficient_bits", "peak_live_states",
                            "shorter_word", "lexicographic_conjugator"],
        "search": "Conjugators of length 0, 1, or 2 in standard braid generators sigma_i^{±1}; candidates are x beta x^{-1}.",
        "cases": results,
        "checks": {
            "all_three_witnesses_tested": len(results) == 3,
            "all_candidate_brackets_equal_base": all(x["all_candidates_preserve_exact_closure_bracket"] for x in results),
            "candidate_counts_correct": all(x["conjugators_tested"] == 1 + 2*(x["strands"]-1) + 4*(x["strands"]-1)**2 for x in results)
        },
        "interpretation": [
            "Every tested candidate is a conjugate of the original braid, so its closure bracket must agree; the implementation also checks this exactly.",
            "Conjugation can increase word length and need not reduce frontier cost; report the best representative found rather than presuming improvement.",
            "The search is exhaustive only over conjugators of length at most two in the chosen standard generators.",
            "It does not search all Markov-equivalent braid presentations and does not establish a global minimum."
        ],
        "source_certificate": "certificados/borromean_stage470_adversarial_laurent_search.json",
        "verifier": "scripts/borromean_stage473_short_conjugation_search.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    (ROOT / "certificados/borromean_stage473_short_conjugation_search.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    for item in results:
        print(f"n={item['strands']} candidates={item['conjugators_tested']} "
              f"base={item['base_objective']} best={item['best_candidate']['objective']} "
              f"x={item['best_candidate']['conjugator']} exact=True")
    print("Stage 473: PASS")


if __name__ == "__main__":
    main()
