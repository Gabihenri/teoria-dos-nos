#!/usr/bin/env python3
"""AH.7.253: exact comparison of the 193-set and 192-set deficits."""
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
    return deficit(193, m) - deficit(192, m)

def conditional_bound(m: int) -> int:
    if m < 576:
        raise ValueError("the improved 193-set bound is asserted only for m>=576")
    return max((1 << m) - deficit(193, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(193, 576))
    assert delta(576) > 0
    for m in range(576, 589):
        assert delta(m + 1) * C(m, 192) > delta(m) * C(m + 1, 192)
    return {str(m): delta(m) for m in range(574, 579)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.253",
        "formula": "D193-D192=C(m,193)-C(m,192)-sum_{r=2}^{191}C(m,r)",
        "delta_574_to_578": values,
        "first_positive_threshold": 576,
        "threshold_audit": "delta(m)<0 for every integer 193<=m<=575; delta(576)>0",
        "monotonicity": "After division by C(m,192), (m-192)/193 increases and every lower-binomial ratio C(m,r)/C(m,192), r<192, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,192)>delta(m)*C(m+1,192), checked for m=576,...,588",
        "conditional_bound": "mu <= max(2^m-D193,3*2^(m-2)) for m>=576, conditional on inherited structural and singleton lemmas.",
        "bound_at_576": conditional_bound(576),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"threshold": 576, "deltas": values, "bound_at_576": result["bound_at_576"]}))

if __name__ == "__main__":
    main()
