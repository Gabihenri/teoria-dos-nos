#!/usr/bin/env python3
"""AH.7.274: exact comparison of the 214-set and 213-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m: int, k: int) -> int:
    return comb(m, k) if m >= k >= 0 else 0

def deficit(k: int, m: int) -> int:
    return C(m, k) - sum((k - 1 - r) * C(m, r) for r in range(2, k - 1))

def delta(m: int) -> int:
    return deficit(214, m) - deficit(213, m)

def conditional_bound(m: int) -> int:
    if m < 639:
        raise ValueError("the improved 214-set bound is asserted only for m>=639")
    return max((1 << m) - deficit(214, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(214, 639))
    assert delta(639) > 0
    for m in range(639, 655):
        assert delta(m + 1) * C(m, 213) > delta(m) * C(m + 1, 213)
    return {str(m): delta(m) for m in range(637, 642)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.274",
        "formula": "D214-D213=C(m,214)-C(m,213)-sum_{r=2}^{212}C(m,r)",
        "delta_637_to_641": values,
        "first_positive_threshold": 639,
        "threshold_audit": "delta(m)<0 for every integer 214<=m<=638; delta(639)>0",
        "normalization": "delta(m)/C(m,213)=(m-212)/214-sum_{r=2}^{212} C(m,r)/C(m,213)",
        "monotonicity": "The first term strictly increases and every lower-binomial ratio strictly decreases for m>=639.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,213)>delta(m)*C(m+1,213), checked for m=639,...,654",
        "conditional_bound": "mu <= max(2^m-D214,3*2^(m-2)) for m>=639, conditional on inherited structural and singleton lemmas.",
        "delta_at_639": delta(639),
        "deficit_at_639": deficit(214, 639),
        "bound_at_639": conditional_bound(639),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"threshold": 639, "deltas": values, "bound_at_639": result["bound_at_639"]}))

if __name__ == "__main__":
    main()
