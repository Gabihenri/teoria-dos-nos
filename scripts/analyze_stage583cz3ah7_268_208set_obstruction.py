#!/usr/bin/env python3
"""AH.7.268: exact comparison of the 208-set and 207-set deficits."""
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
    return deficit(208, m) - deficit(207, m)

def conditional_bound(m: int) -> int:
    if m < 621:
        raise ValueError("the improved 208-set bound is asserted only for m>=621")
    return max((1 << m) - deficit(208, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(208, 621))
    assert delta(621) > 0
    for m in range(621, 637):
        assert delta(m + 1) * C(m, 207) > delta(m) * C(m + 1, 207)
    return {str(m): delta(m) for m in range(619, 624)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.268",
        "formula": "D208-D207=C(m,208)-C(m,207)-sum_{r=2}^{206}C(m,r)",
        "delta_619_to_623": values,
        "first_positive_threshold": 621,
        "threshold_audit": "delta(m)<0 for every integer 208<=m<=620; delta(621)>0",
        "normalization": "delta(m)/C(m,207)=(m-207)/208-sum_{r=2}^{206} C(m,r)/C(m,207)",
        "monotonicity": "The first term strictly increases and every lower-binomial ratio strictly decreases for m>=621.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,207)>delta(m)*C(m+1,207), checked for m=621,...,636",
        "conditional_bound": "mu <= max(2^m-D208,3*2^(m-2)) for m>=621, conditional on inherited structural and singleton lemmas.",
        "delta_at_621": delta(621),
        "deficit_at_621": deficit(208, 621),
        "bound_at_621": conditional_bound(621),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 621, "deltas": values, "bound_at_621": result["bound_at_621"]}))

if __name__ == "__main__":
    main()
