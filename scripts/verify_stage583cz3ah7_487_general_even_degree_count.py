#!/usr/bin/env python3
"""AH.7.487: symbolic count of moment representatives under reversal."""
import json


def counts_for_even_degree(n: int) -> dict:
    if n < 2 or n % 2:
        raise ValueError("n must be an even integer >= 2")
    k = n // 2
    raw = 8 * (n + 1)
    independent = 4 * (k + 1) + 2 * (n + 1)
    reconstructed = raw - independent
    assert independent == 4 * n + 6
    assert reconstructed == 4 * n + 2
    return {
        "degree": n,
        "fixed_classes": 4,
        "reversed_class_pairs": 2,
        "raw_positions": raw,
        "independent_positions": independent,
        "reconstructed_positions": reconstructed,
    }


def cumulative_counts(r: int) -> dict:
    if r < 1:
        raise ValueError("r must be >= 1")
    rows = [counts_for_even_degree(2 * k) for k in range(1, r + 1)]
    raw = sum(x["raw_positions"] for x in rows)
    independent = sum(x["independent_positions"] for x in rows)
    reconstructed = sum(x["reconstructed_positions"] for x in rows)
    assert raw == 8 * r * (r + 2)
    assert independent == 4 * r * r + 10 * r
    assert reconstructed == 4 * r * r + 6 * r
    return {
        "r": r,
        "degrees": rows,
        "raw_positions": raw,
        "independent_positions": independent,
        "reconstructed_positions": reconstructed,
        "identity_holds": raw == independent + reconstructed,
        "logical_scope": "Orbit count conditional on mixed-moment transposition; it does not prove the transposition identity at unverified degrees."
    }


if __name__ == "__main__":
    print(json.dumps({
        "per_degree": [counts_for_even_degree(n) for n in (2, 4, 6, 8)],
        "cumulative_r4": cumulative_counts(4),
        "cumulative_r10": cumulative_counts(10),
    }, sort_keys=True))
