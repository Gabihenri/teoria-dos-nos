#!/usr/bin/env python3
"""AH.7.233: exact comparison of the 173-set and 172-set deficits."""
from __future__ import annotations
import argparse
import json
from math import comb
from pathlib import Path


def C(m: int, k: int) -> int:
    return comb(m, k) if m >= k >= 0 else 0


def deficit(k: int, m: int) -> int:
    return C(m, k) - sum((k - 1 - r) * C(m, r) for r in range(2, k - 1))


def delta(m: int) -> int:
    return deficit(173, m) - deficit(172, m)


def conditional_bound(m: int) -> int:
    if m < 516:
        raise ValueError("the improved 173-set bound is asserted only for m>=516")
    return max((1 << m) - deficit(173, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    # Exhaust the full admissible integer interval before the first positive value.
    assert all(delta(m) < 0 for m in range(173, 516))
    assert delta(516) > 0
    # Exact cross-multiplication verifies strict increase of delta/C(m,172).
    for m in range(516, 529):
        assert delta(m + 1) * C(m, 172) > delta(m) * C(m + 1, 172)
    return {str(m): delta(m) for m in range(513, 521)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.233",
        "formula": "D173-D172=C(m,173)-C(m,172)-sum_{r=2}^{171}C(m,r)",
        "delta_513_to_520": values,
        "first_positive_threshold": 516,
        "threshold_audit": "delta(m)<0 for every integer 173<=m<=515; delta(516)>0",
        "monotonicity": "After division by C(m,172), (m-172)/173 increases and every lower-binomial ratio C(m,r)/C(m,172), r<172, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,172)>delta(m)*C(m+1,172), checked for m=516,...,528",
        "conditional_bound": "mu <= max(2^m-D173,3*2^(m-2)) for m>=516, conditional on inherited structural and singleton lemmas.",
        "bound_at_516": conditional_bound(516),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 516, "deltas": values, "bound_at_516": result["bound_at_516"]}))


if __name__ == "__main__":
    main()
