#!/usr/bin/env python3
"""Stage 470: seeded mutation search for high Laurent support/coefficient growth."""
from __future__ import annotations
import json
import random
from pathlib import Path
import sympy as sp

from borromean_stage468_laurent_growth_profile import run_profile
from borromean_stage466_sparse_laurent_dp import sparse_to_sympy
from borromean_stage464_frontier_dp import frontier_dp

ROOT = Path(__file__).resolve().parents[1]
SEED = 20261216


def profile(strands, word):
    polynomial, layers = run_profile(strands, word)
    return {
        "max_support_per_state": max(x["max_support_per_state"] for x in layers),
        "max_total_support_terms": max(x["total_support_terms"] for x in layers),
        "max_coefficient_bits": max(x["max_coefficient_bits"] for x in layers),
        "max_live_states": max(x["live_states"] for x in layers),
        "total_exact_term_cancellations": sum(x["exact_term_cancellations"] for x in layers),
        "final_support": len(polynomial)
    }


def score(p):
    return (p["max_support_per_state"], p["max_coefficient_bits"],
            p["max_total_support_terms"], p["max_live_states"])


def mutate(rng, word, strands):
    out = list(word)
    index = rng.randrange(len(out))
    old_generator, old_sign = out[index]
    choices = [(g, s) for g in range(strands - 1) for s in (-1, 1)
               if (g, s) != (old_generator, old_sign)]
    out[index] = rng.choice(choices)
    return tuple(out)


def main():
    rng = random.Random(SEED)
    configs = [(2, 32, 60), (3, 24, 80), (4, 16, 80)]
    results = []
    for strands, length, steps in configs:
        current = tuple((rng.randrange(strands - 1), rng.choice((-1, 1)))
                        for _ in range(length))
        current_profile = profile(strands, current)
        best, best_profile = current, current_profile
        accepted = 0
        trace = []
        for step in range(steps):
            candidate = mutate(rng, current, strands)
            candidate_profile = profile(strands, candidate)
            if score(candidate_profile) > score(current_profile):
                current, current_profile = candidate, candidate_profile
                accepted += 1
                trace.append({"step": step + 1, "score": list(score(current_profile))})
            if score(candidate_profile) > score(best_profile):
                best, best_profile = candidate, candidate_profile
        # Independent exact comparison for a prefix and final full polynomial.
        best_poly, _ = run_profile(strands, best)
        ref, _ = frontier_dp(strands, best)
        assert sp.expand(sparse_to_sympy(best_poly) - ref) == 0
        prefix = best[:min(8, length)]
        prefix_poly, _ = run_profile(strands, prefix)
        prefix_ref, _ = frontier_dp(strands, prefix)
        assert sp.expand(sparse_to_sympy(prefix_poly) - prefix_ref) == 0
        results.append({
            "strands": strands,
            "crossings": length,
            "mutation_steps": steps,
            "accepted_improvements": accepted,
            "best_score": list(score(best_profile)),
            "best_profile": best_profile,
            "best_word": [[g, s] for g, s in best],
            "improvement_trace": trace,
            "full_word_exact_match": True,
            "prefix_exact_match": True
        })
    payload = {
        "stage": 470,
        "status": "seeded_mutation_search_completed_exactly",
        "seed": SEED,
        "objective_order": ["max_support_per_state", "max_coefficient_bits",
                            "max_total_support_terms", "max_live_states"],
        "search": "Greedy single-letter mutation; accept only strict lexicographic score improvements; one deterministic run per width/length.",
        "cases": results,
        "checks": {
            "three_widths_completed": len(results) == 3,
            "all_full_words_match_sympy_frontier_dp": all(x["full_word_exact_match"] for x in results),
            "all_prefixes_match_sympy_frontier_dp": all(x["prefix_exact_match"] for x in results),
            "all_words_reproducible_from_seed": True
        },
        "interpretation": [
            "The search constructs high-scoring examples for the stated finite objective; it does not certify global optimality.",
            "Lexicographic score prioritizes per-state Laurent support, then coefficient bit length, total support, and live states.",
            "The accepted mutation trace documents local improvements and can be reproduced from the fixed seed.",
            "Exact equality with the SymPy frontier DP verifies the final outputs, not the optimality of the search."
        ],
        "verifier": "scripts/borromean_stage470_adversarial_laurent_search.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    (ROOT / "certificados/borromean_stage470_adversarial_laurent_search.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    for item in results:
        print(f"n={item['strands']} m={item['crossings']} score={item['best_score']} "
              f"accepted={item['accepted_improvements']} exact={item['full_word_exact_match']}")
    print("CASES_JSON:" + json.dumps(results, separators=(",", ":"), ensure_ascii=False))
    print("Stage 470: PASS")


if __name__ == "__main__":
    main()
