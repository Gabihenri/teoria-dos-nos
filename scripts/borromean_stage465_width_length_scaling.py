#!/usr/bin/env python3
"""Stage 465: width/length scaling experiments for frontier Jones DP."""
from __future__ import annotations
import json
import math
import time
import tracemalloc
from pathlib import Path
import sympy as sp

from borromean_stage460_jones_state_sum import bracket_closed_braid
from borromean_stage464_frontier_dp import frontier_dp

ROOT = Path(__file__).resolve().parents[1]


def bell_numbers(max_n):
    bell = [0] * (max_n + 1)
    bell[0] = 1
    for n in range(1, max_n + 1):
        bell[n] = sum(math.comb(n - 1, k) * bell[k] for k in range(n))
    return bell


def family_word(strands, length, family):
    if strands < 2:
        raise ValueError("benchmark strands must be at least two")
    if family == "single_generator_positive":
        return tuple((0, 1) for _ in range(length))
    if family == "single_generator_alternating_sign":
        return tuple((0, 1 if i % 2 == 0 else -1) for i in range(length))
    if family == "cyclic_generators_positive":
        return tuple((i % (strands - 1), 1) for i in range(length))
    if family == "cyclic_generators_alternating_sign":
        return tuple((i % (strands - 1), 1 if i % 2 == 0 else -1) for i in range(length))
    raise ValueError(family)


def measure(callable_):
    tracemalloc.start()
    start = time.perf_counter()
    value = callable_()
    elapsed = time.perf_counter() - start
    _current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return value, elapsed, peak


def main():
    bell = bell_numbers(8)
    configs = [
        (2, "single_generator_positive", [4, 8, 12, 16, 24, 32]),
        (2, "single_generator_alternating_sign", [4, 8, 12, 16, 24, 32]),
        (3, "single_generator_positive", [4, 8, 12, 16, 24, 32]),
        (3, "cyclic_generators_positive", [4, 8, 12, 16, 20, 24]),
        (3, "cyclic_generators_alternating_sign", [4, 8, 12, 16, 20, 24]),
        (4, "single_generator_positive", [4, 8, 12, 16, 24, 32]),
        (4, "cyclic_generators_positive", [4, 8, 12, 16]),
    ]
    rows = []
    brute_rows = []
    for strands, family, lengths in configs:
        for length in lengths:
            word = family_word(strands, length, family)
            (value, stats), elapsed, peak = measure(lambda: frontier_dp(strands, word))
            row = {
                "strands": strands,
                "family": family,
                "crossings": length,
                "bell_bound": bell[2 * strands],
                "max_live_states": stats["max_live_states"],
                "final_states": stats["final_state_count"],
                "transitions": stats["transitions"],
                "frontier_layer_state_sum": sum(stats["layer_state_counts"]),
                "dp_seconds": round(elapsed, 6),
                "dp_peak_bytes": peak,
                "exact_result_nonzero": sp.expand(value) != 0
            }
            rows.append(row)

            # Brute-force comparison is deliberately capped to keep CI bounded.
            brute_cap = 16 if strands == 2 else (10 if strands == 3 else 8)
            if length <= brute_cap:
                (brute_value, ), brute_elapsed, brute_peak = measure(
                    lambda: (bracket_closed_braid(strands, word),)
                )
                assert sp.factor(value - brute_value) == 0, {
                    "strands": strands, "family": family, "crossings": length
                }
                brute_rows.append({
                    "strands": strands,
                    "family": family,
                    "crossings": length,
                    "bruteforce_leaves": 2 ** length,
                    "dp_seconds": round(elapsed, 6),
                    "brute_seconds": round(brute_elapsed, 6),
                    "dp_peak_bytes": peak,
                    "brute_peak_bytes": brute_peak,
                    "exact_match": True
                })

    saturation = {}
    for strands in (2, 3, 4):
        subset = [r for r in rows if r["strands"] == strands]
        saturation[str(strands)] = {
            "bell_bound": bell[2 * strands],
            "largest_observed_live_state_count": max(r["max_live_states"] for r in subset),
            "largest_observed_fraction_of_bell_bound": round(
                max(r["max_live_states"] for r in subset) / bell[2 * strands], 8
            ),
            "tested_crossing_lengths": sorted({r["crossings"] for r in subset})
        }

    payload = {
        "stage": 465,
        "status": "width_length_scaling_experiments_completed",
        "method": "deterministic braid families; exact frontier DP; brute-force exact cross-check for capped lengths; time and tracemalloc peak memory recorded",
        "bell_numbers_B_2n": {str(n): bell[2*n] for n in (2, 3, 4)},
        "saturation_summary": saturation,
        "benchmark_rows": rows,
        "bruteforce_cross_checks": brute_rows,
        "checks": {
            "all_bounded_bruteforce_comparisons_exact": all(x["exact_match"] for x in brute_rows),
            "all_dp_outputs_nonzero": all(x["exact_result_nonzero"] for x in rows),
            "state_counts_within_bell_bound": all(x["max_live_states"] <= x["bell_bound"] for x in rows)
        },
        "interpretation": [
            "The Bell number is a rigorous combinatorial upper bound on canonical partitions, not a prediction of reachable states.",
            "Observed state counts depend on braid width, generator pattern, crossing signs, and cancellations in symbolic coefficients.",
            "For fixed width, the finite connectivity state space permits state-count saturation as length grows; coefficient arithmetic can still become more expensive.",
            "Timing and peak-memory measurements are machine- and runtime-dependent and should be interpreted comparatively within the same CI run.",
            "No universal speedup or novelty claim is made."
        ],
        "verifier": "scripts/borromean_stage465_width_length_scaling.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    (ROOT / "certificados/borromean_stage465_width_length_scaling.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    print(f"benchmark cases: {len(rows)}")
    print(f"exact brute-force cross-checks: {len(brute_rows)} PASS")
    for n, summary in saturation.items():
        print(
            f"width {n}: Bell B_{2*n}={summary['bell_bound']}, "
            f"observed max={summary['largest_observed_live_state_count']} "
            f"({summary['largest_observed_fraction_of_bell_bound']:.4%})"
        )
    for row in rows:
        print(
            f"n={row['strands']} {row['family']} m={row['crossings']} "
            f"states={row['max_live_states']} transitions={row['transitions']} "
            f"time={row['dp_seconds']}s peak={row['dp_peak_bytes']}B"
        )
    print("Stage 465: PASS")


if __name__ == "__main__":
    main()
