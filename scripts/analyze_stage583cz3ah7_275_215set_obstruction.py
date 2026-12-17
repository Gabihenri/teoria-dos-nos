#!/usr/bin/env python3
"""AH.7.275: exact comparison of the 215-set and 214-set deficits."""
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
    return deficit(215, m) - deficit(214, m)

def conditional_bound(m: int) -> int:
    if m < 642:
        raise ValueError("the improved 215-set bound is asserted only for m>=642")
    return max((1 << m) - deficit(215, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(215, 642))
    assert delta(642) > 0
    for m in range(642, 658):
        assert delta(m + 1) * C(m, 214) > delta(m) * C(m + 1, 214)
    return {str(m): delta(m) for m in range(640, 645)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.275",
        "formula": "D215-D214=C(m,215)-C(m,214)-sum_{r=2}^{213}C(m,r)",
        "delta_640_to_644": values,
        "first_positive_threshold": 642,
        "threshold_audit": "delta(m)<0 for every integer 215<=m<=641; delta(642)>0",
        "normalization": "delta(m)/C(m,214)=(m-214)/215-sum_{r=2}^{213} C(m,r)/C(m,214)",
        "monotonicity": "The first term strictly increases and every lower-binomial ratio strictly decreases for m>=642.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,214)>delta(m)*C(m+1,214), checked for m=642,...,657",
        "conditional_bound": "mu <= max(2^m-D215,3*2^(m-2)) for m>=642, conditional on inherited structural and singleton lemmas.",
        "delta_at_642": delta(642),
        "deficit_at_642": deficit(215, 642),
        "bound_at_642": conditional_bound(642),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 642, "deltas": values, "bound_at_642": result["bound_at_642"]}))

if __name__ == "__main__":
    main()
