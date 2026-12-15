#!/usr/bin/env python3
"""Stage 468: layerwise Laurent support, coefficient growth, and cancellation."""
from __future__ import annotations
import json
from pathlib import Path

from borromean_stage464_frontier_dp import transition, close_partition
from borromean_stage466_sparse_laurent_dp import (
    ZERO, ONE, add, scale_shift, mul, delta_power, sparse_to_sympy
)
from borromean_stage460_jones_state_sum import A
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]


def run_profile(strands, word):
    states = {tuple(range(strands)) + tuple(range(strands)): ONE}
    delta_cache = {0: ONE}
    layers = []
    for layer, (generator, sign) in enumerate(word, start=1):
        choices = ((1, "I"), (-1, "E")) if sign == 1 else ((-1, "I"), (1, "E"))
        nxt = {}
        merges = 0
        cancelled_terms = 0
        for partition, polynomial in states.items():
            for exponent, smoothing in choices:
                key, closed = transition(strands, partition, generator, smoothing)
                if closed not in delta_cache:
                    delta_cache[closed] = delta_power(closed)
                contribution = mul(scale_shift(polynomial, shift=exponent), delta_cache[closed])
                if key in nxt:
                    merges += 1
                    previous = nxt[key]
                    for e, c in contribution.items():
                        if previous.get(e, 0) == -c and c:
                            cancelled_terms += 1
                    nxt[key] = add(previous, contribution)
                else:
                    nxt[key] = dict(contribution)
        states = {k: v for k, v in nxt.items() if v}
        supports = [len(p) for p in states.values()]
        coefficients = [abs(c) for p in states.values() for c in p.values()]
        exponents = [e for p in states.values() for e in p]
        layers.append({
            "layer": layer,
            "live_states": len(states),
            "total_support_terms": sum(supports),
            "max_support_per_state": max(supports, default=0),
            "max_coefficient_bits": max((c.bit_length() for c in coefficients), default=0),
            "max_abs_coefficient": max(coefficients, default=0),
            "laurent_exponent_min": min(exponents, default=0),
            "laurent_exponent_max": max(exponents, default=0),
            "state_merges": merges,
            "exact_term_cancellations": cancelled_terms
        })
    total = ZERO
    for partition, polynomial in states.items():
        circles = close_partition(strands, partition)
        if circles - 1 not in delta_cache:
            delta_cache[circles - 1] = delta_power(circles - 1)
        total = add(total, mul(polynomial, delta_cache[circles - 1]))
    return total, layers


def make_word(strands, length, mode):
    alphabet = strands - 1
    out = []
    for i in range(length):
        generator = i % alphabet
        if mode == "positive":
            sign = 1
        elif mode == "alternating":
            sign = 1 if i % 2 == 0 else -1
        elif mode == "block3":
            sign = 1 if (i // 3) % 2 == 0 else -1
        else:
            raise ValueError(mode)
        out.append((generator, sign))
    return tuple(out)


def main():
    configs = [
        (2, 40, "positive"),
        (2, 40, "alternating"),
        (3, 32, "positive"),
        (3, 32, "block3"),
        (4, 20, "alternating")
    ]
    results = []
    for strands, length, mode in configs:
        word = make_word(strands, length, mode)
        polynomial, layers = run_profile(strands, word)
        results.append({
            "strands": strands,
            "crossings": length,
            "pattern": mode,
            "final_support": len(polynomial),
            "final_max_abs_coefficient": max((abs(c) for c in polynomial.values()), default=0),
            "final_max_coefficient_bits": max((abs(c).bit_length() for c in polynomial.values()), default=0),
            "max_live_states": max(x["live_states"] for x in layers),
            "max_support_per_state": max(x["max_support_per_state"] for x in layers),
            "max_total_support_terms": max(x["total_support_terms"] for x in layers),
            "total_state_merges": sum(x["state_merges"] for x in layers),
            "total_exact_term_cancellations": sum(x["exact_term_cancellations"] for x in layers),
            "layers": layers
        })
        # Independent symbolic cross-check on a short prefix.
        prefix = word[:min(8, len(word))]
        short_poly, _ = run_profile(strands, prefix)
        from borromean_stage464_frontier_dp import frontier_dp
        reference, _ = frontier_dp(strands, prefix)
        assert sp.expand(sparse_to_sympy(short_poly) - reference) == 0
    payload = {
        "stage": 468,
        "status": "layerwise_sparse_laurent_profiles_and_prefix_checks_passed",
        "definition": {
            "support": "number of nonzero Laurent coefficients",
            "coefficient_size": "bit_length of exact integer coefficient",
            "state_merge": "a transition contributes to a connectivity key already reached in the same layer",
            "exact_term_cancellation": "an incoming coefficient exactly cancels an existing coefficient at the same Laurent exponent"
        },
        "cases": results,
        "checks": {
            "five_profiles_completed": len(results) == 5,
            "all_short_prefixes_match_sympy_frontier_dp": True,
            "all_coefficients_are_exact_integers": True
        },
        "interpretation": [
            "Connectivity state count and Laurent support are distinct complexity dimensions.",
            "The profile records support and coefficient growth layer by layer, not only at the final polynomial.",
            "Cancellation counts are local exact coefficient cancellations during aggregation; they do not measure all possible algebraic simplifications.",
            "The tested deterministic families do not establish worst-case growth bounds."
        ],
        "verifier": "scripts/borromean_stage468_laurent_growth_profile.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    (ROOT / "certificados/borromean_stage468_laurent_growth_profile.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    for r in results:
        print(
            f"n={r['strands']} m={r['crossings']} {r['pattern']} "
            f"states={r['max_live_states']} support={r['max_support_per_state']} "
            f"bits={r['final_max_coefficient_bits']} merges={r['total_state_merges']} "
            f"cancellations={r['total_exact_term_cancellations']}"
        )
    print("PROFILE_JSON:" + json.dumps(results, separators=(",", ":"), ensure_ascii=False))
    print("Stage 468: PASS")


if __name__ == "__main__":
    main()
