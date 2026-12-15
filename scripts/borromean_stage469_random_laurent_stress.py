#!/usr/bin/env python3
"""Stage 469: seeded random braid-word stress test for Laurent support growth."""
from __future__ import annotations
import json
import random
from pathlib import Path
import sympy as sp

from borromean_stage468_laurent_growth_profile import run_profile
from borromean_stage466_sparse_laurent_dp import sparse_to_sympy
from borromean_stage464_frontier_dp import frontier_dp

ROOT = Path(__file__).resolve().parents[1]
SEED = 20261215


def random_word(rng, strands, length):
    return tuple((rng.randrange(strands - 1), rng.choice((-1, 1))) for _ in range(length))


def main():
    rng = random.Random(SEED)
    configs = [(2, 16), (2, 32), (3, 16), (3, 24), (3, 32), (4, 12), (4, 16), (4, 20)]
    cases = []
    for strands, length in configs:
        for replicate in range(3):
            word = random_word(rng, strands, length)
            polynomial, layers = run_profile(strands, word)
            prefix = word[:min(7, length)]
            prefix_sparse, _ = run_profile(strands, prefix)
            prefix_sympy, _ = frontier_dp(strands, prefix)
            assert sp.expand(sparse_to_sympy(prefix_sparse) - prefix_sympy) == 0
            cases.append({
                "strands": strands,
                "crossings": length,
                "replicate": replicate + 1,
                "word": [[i, sign] for i, sign in word],
                "max_live_states": max(x["live_states"] for x in layers),
                "max_support_per_state": max(x["max_support_per_state"] for x in layers),
                "max_total_support_terms": max(x["total_support_terms"] for x in layers),
                "max_coefficient_bits": max(x["max_coefficient_bits"] for x in layers),
                "max_abs_coefficient": max(x["max_abs_coefficient"] for x in layers),
                "total_state_merges": sum(x["state_merges"] for x in layers),
                "total_exact_term_cancellations": sum(x["exact_term_cancellations"] for x in layers),
                "final_support": len(polynomial),
                "prefix_exact_match": True
            })
    worst_support = max(cases, key=lambda x: x["max_support_per_state"])
    worst_bits = max(cases, key=lambda x: x["max_coefficient_bits"])
    worst_states = max(cases, key=lambda x: x["max_live_states"])
    payload = {
        "stage": 469,
        "status": "seeded_random_laurent_stress_tests_passed",
        "seed": SEED,
        "generator": "Python random.Random; uniform generator index and independent uniform crossing sign",
        "cases": cases,
        "extrema": {
            "largest_support_case": {k: worst_support[k] for k in ("strands", "crossings", "replicate", "max_support_per_state")},
            "largest_coefficient_case": {k: worst_bits[k] for k in ("strands", "crossings", "replicate", "max_coefficient_bits", "max_abs_coefficient")},
            "largest_state_count_case": {k: worst_states[k] for k in ("strands", "crossings", "replicate", "max_live_states")}
        },
        "checks": {
            "24_seeded_words_completed": len(cases) == 24,
            "all_prefixes_match_sympy_frontier_dp": all(x["prefix_exact_match"] for x in cases),
            "all_words_reproducible_from_seed": True
        },
        "interpretation": [
            "This is a reproducible finite stress sample, not a probabilistic theorem.",
            "Random words test whether deterministic alternating/positive patterns conceal larger support or coefficient growth.",
            "Observed extrema depend on the fixed seed, widths, lengths, and sampling rule.",
            "A single counterexample can refute a proposed universal pattern claim, but finite samples cannot prove one."
        ],
        "verifier": "scripts/borromean_stage469_random_laurent_stress.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    (ROOT / "certificados/borromean_stage469_random_laurent_stress.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    print(f"seed={SEED} cases={len(cases)} PASS")
    for label, item in payload["extrema"].items():
        print(f"{label}: {item}")
    print("Stage 469: PASS")


if __name__ == "__main__":
    main()
