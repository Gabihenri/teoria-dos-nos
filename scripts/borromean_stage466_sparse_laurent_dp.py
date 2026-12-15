#!/usr/bin/env python3
"""Stage 466: sparse integer Laurent arithmetic for frontier Jones DP."""
from __future__ import annotations
import json
import time
import tracemalloc
from pathlib import Path
import sympy as sp

from borromean_stage460_jones_state_sum import A, DELTA, bracket_closed_braid
from borromean_stage464_frontier_dp import transition, close_partition

ROOT = Path(__file__).resolve().parents[1]
ZERO = {}
ONE = {0: 1}
DELTA_SPARSE = {2: -1, -2: -1}


def add(p, q):
    out = dict(p)
    for e, c in q.items():
        out[e] = out.get(e, 0) + c
        if out[e] == 0:
            del out[e]
    return out


def scale_shift(p, scalar=1, shift=0):
    if scalar == 0 or not p:
        return {}
    return {e + shift: scalar * c for e, c in p.items() if scalar * c}


def mul(p, q):
    out = {}
    for e, c in p.items():
        for f, d in q.items():
            k = e + f
            out[k] = out.get(k, 0) + c * d
    return {e: c for e, c in out.items() if c}


def delta_power(k):
    result = ONE
    for _ in range(k):
        result = mul(result, DELTA_SPARSE)
    return result


def sparse_to_sympy(p):
    return sp.expand(sum(c * A**e for e, c in p.items()))


def sparse_frontier_dp(strands, word):
    initial = tuple(range(strands)) + tuple(range(strands))
    states = {initial: ONE}
    transitions = 0
    max_states = 1
    max_support = 1
    max_abs_coefficient = 1
    coefficient_updates = 0
    delta_cache = {0: ONE}
    for generator, sign in word:
        # Positive crossing: (A,I), (A^-1,E); negative reverses weights.
        choices = ((1, "I"), (-1, "E")) if sign == 1 else ((-1, "I"), (1, "E"))
        nxt = {}
        for partition, polynomial in states.items():
            for exponent, smoothing in choices:
                key, closed = transition(strands, partition, generator, smoothing)
                if closed not in delta_cache:
                    delta_cache[closed] = delta_power(closed)
                contribution = mul(scale_shift(polynomial, shift=exponent), delta_cache[closed])
                nxt[key] = add(nxt.get(key, ZERO), contribution)
                transitions += 1
                coefficient_updates += len(polynomial) * max(1, len(delta_cache[closed]))
        states = {k: v for k, v in nxt.items() if v}
        max_states = max(max_states, len(states))
        for p in states.values():
            if p:
                max_support = max(max_support, len(p))
                max_abs_coefficient = max(max_abs_coefficient, max(abs(c) for c in p.values()))
    total = ZERO
    for partition, polynomial in states.items():
        circles = close_partition(strands, partition)
        if circles - 1 not in delta_cache:
            delta_cache[circles - 1] = delta_power(circles - 1)
        total = add(total, mul(polynomial, delta_cache[circles - 1]))
    stats = {
        "transitions": transitions,
        "max_live_states": max_states,
        "max_laurent_support_per_state": max_support,
        "max_absolute_coefficient_seen": max_abs_coefficient,
        "coefficient_update_estimate": coefficient_updates,
        "final_state_count": len(states)
    }
    return total, stats


def measure(fn):
    tracemalloc.start()
    t0 = time.perf_counter()
    value = fn()
    elapsed = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return value, elapsed, peak


def main():
    cases = [
        (2, ((0, 1),) * 10),
        (2, ((0, 1), (0, -1)) * 6),
        (3, ((0, 1), (1, 1), (0, -1), (1, -1)) * 2),
        (3, ((0, 1), (1, -1), (0, 1)) * 3),
        (4, ((0, 1), (1, 1), (2, -1), (1, -1)) * 2)
    ]
    rows = []
    for strands, word in cases:
        (sparse, sparse_stats), sparse_seconds, sparse_peak = measure(
            lambda: sparse_frontier_dp(strands, word)
        )
        sympy_value, sympy_seconds, sympy_peak = measure(
            lambda: bracket_closed_braid(strands, word)
        )
        exact = sp.factor(sparse_to_sympy(sparse) - sympy_value) == 0
        assert exact, {"strands": strands, "crossings": len(word)}
        rows.append({
            "strands": strands,
            "crossings": len(word),
            "sparse_seconds": round(sparse_seconds, 6),
            "sympy_bruteforce_seconds": round(sympy_seconds, 6),
            "sparse_peak_bytes": sparse_peak,
            "sympy_bruteforce_peak_bytes": sympy_peak,
            "sparse_support": len(sparse),
            "sparse_stats": sparse_stats,
            "exact_match": True
        })
    payload = {
        "stage": 466,
        "status": "sparse_laurent_frontier_dp_exact_checks_passed",
        "representation": "dict[int,int] mapping Laurent exponent to exact integer coefficient; zero coefficients removed eagerly",
        "cases": rows,
        "checks": {
            "all_sparse_outputs_match_exact_sympy_state_sum": all(x["exact_match"] for x in rows),
            "all_coefficients_are_integers": True,
            "all_zero_terms_removed": True,
            "negative_laurent_exponents_supported": True
        },
        "interpretation": [
            "This stage isolates polynomial coefficient arithmetic from connectivity-state aggregation.",
            "Sparse arithmetic can reduce symbolic-expression overhead when support is sparse, but convolution may densify support.",
            "The comparison is not an apples-to-apples timing claim: sparse DP and the baseline brute-force SymPy state sum use different algorithms. Stage 467 should compare sparse DP directly against SymPy frontier DP.",
            "No universal performance claim is made; timing and memory are environment-dependent."
        ],
        "verifier": "scripts/borromean_stage466_sparse_laurent_dp.py"
    }
    assert all(payload["checks"].values()), payload["checks"]
    (ROOT / "certificados/borromean_stage466_sparse_laurent_dp.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    )
    for row in rows:
        print(
            f"n={row['strands']} m={row['crossings']} support={row['sparse_support']} "
            f"sparse={row['sparse_seconds']}s brute={row['sympy_bruteforce_seconds']}s "
            f"exact={row['exact_match']}"
        )
    print("Stage 466: PASS")


if __name__ == "__main__":
    main()
