#!/usr/bin/env python3
"""Stage 467: paired SymPy-vs-sparse Laurent frontier-DP benchmark."""
from __future__ import annotations
import json
import time
import tracemalloc
from pathlib import Path
import sympy as sp

from borromean_stage464_frontier_dp import frontier_dp
from borromean_stage466_sparse_laurent_dp import sparse_frontier_dp, sparse_to_sympy

ROOT = Path(__file__).resolve().parents[1]


def measure(fn):
    tracemalloc.start()
    t0 = time.perf_counter()
    result = fn()
    elapsed = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, elapsed, peak


def cases():
    return [
        (2, tuple((0, 1) for _ in range(20)), "two_strand_positive"),
        (2, tuple((0, 1 if i % 2 == 0 else -1) for i in range(24)), "two_strand_alternating"),
        (3, tuple((i % 2, 1 if i % 3 else -1) for i in range(18)), "three_strand_mixed"),
        (3, tuple(((0, 1), (1, 1), (0, -1), (1, -1))[i % 4] for i in range(20)), "three_strand_cyclic"),
        (4, tuple(((0, 1), (1, -1), (2, 1))[i % 3] for i in range(12)), "four_strand_cyclic")
    ]


def main():
    rows = []
    for strands, word, label in cases():
        (sympy_value, sympy_stats), sympy_seconds, sympy_peak = measure(
            lambda: frontier_dp(strands, word)
        )
        (sparse_value, sparse_stats), sparse_seconds, sparse_peak = measure(
            lambda: sparse_frontier_dp(strands, word)
        )
        exact = sp.factor(sympy_value - sparse_to_sympy(sparse_value)) == 0
        assert exact, {"case": label, "strands": strands, "crossings": len(word)}
        assert sympy_stats["max_live_states"] == sparse_stats["max_live_states"]
        assert sympy_stats["transitions"] == sparse_stats["transitions"]
        rows.append({
            "case": label,
            "strands": strands,
            "crossings": len(word),
            "sympy_frontier_seconds": round(sympy_seconds, 6),
            "sparse_frontier_seconds": round(sparse_seconds, 6),
            "sympy_frontier_peak_bytes": sympy_peak,
            "sparse_frontier_peak_bytes": sparse_peak,
            "sympy_max_live_states": sympy_stats["max_live_states"],
            "sparse_max_live_states": sparse_stats["max_live_states"],
            "transitions": sparse_stats["transitions"],
            "sympy_transitions": sympy_stats["transitions"],
            "sympy_exact_support": len(sp.expand(sympy_value).as_coefficients_dict()) if sympy_value != 0 else 0,
            "sparse_support": len(sparse_value),
            "exact_match": True
        })
    payload = {
        "stage": 467,
        "status": "paired_frontier_arithmetic_benchmarks_passed",
        "comparison_design": "same braid words, same frontier-connectivity transition function, same state counts and transition counts; only coefficient representation differs",
        "cases": rows,
        "checks": {
            "all_polynomials_match_exactly": all(r["exact_match"] for r in rows),
            "state_counts_identical": all(r["sympy_max_live_states"] == r["sparse_max_live_states"] for r in rows),
            "transition_counts_identical": all(r["transitions"] == r["sympy_transitions"] for r in rows),
            "support_sizes_match": all(r["sympy_exact_support"] == r["sparse_support"] for r in rows)
        },
        "interpretation": [
            "This paired design isolates coefficient representation while holding the combinatorial DP transitions fixed.",
            "Runtime and traced peak memory are environment-dependent; report ratios descriptively and do not infer universal complexity improvements.",
            "Equal state and transition counts verify that any observed difference is not caused by a changed connectivity algorithm.",
            "The support-size check compares the exact Laurent support after symbolic expansion with the sparse dictionary support."
        ],
        "verifier": "scripts/borromean_stage467_paired_frontier_benchmark.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    (ROOT / "certificados/borromean_stage467_paired_frontier_benchmark.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    for r in rows:
        print(
            f"{r['case']}: m={r['crossings']} states={r['sympy_max_live_states']} "
            f"SymPy={r['sympy_frontier_seconds']}s sparse={r['sparse_frontier_seconds']}s "
            f"memory={r['sympy_frontier_peak_bytes']}/{r['sparse_frontier_peak_bytes']} "
            f"exact={r['exact_match']}"
        )
    print("Stage 467: PASS")


if __name__ == "__main__":
    main()
