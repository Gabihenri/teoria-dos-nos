#!/usr/bin/env python3
"""AH.7.270: exact comparison of the 210-set and 209-set deficits."""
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
    return deficit(210, m) - deficit(209, m)

def conditional_bound(m: int) -> int:
    if m < 627:
        raise ValueError("the improved 210-set bound is asserted only for m>=627")
    return max((1 << m) - deficit(210, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(210, 627))
    assert delta(627) > 0
    for m in range(627, 643):
        assert delta(m + 1) * C(m, 209) > delta(m) * C(m + 1, 209)
    return {str(m): delta(m) for m in range(625, 630)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.270",
        "formula": "D210-D209=C(m,210)-C(m,209)-sum_{r=2}^{208}C(m,r)",
        "delta_625_to_629": values,
        "first_positive_threshold": 627,
        "threshold_audit": "delta(m)<0 for every integer 210<=m<=626; delta(627)>0",
        "normalization": "delta(m)/C(m,209)=(m-209)/210-sum_{r=2}^{208} C(m,r)/C(m,209)",
        "monotonicity": "The first term strictly increases and every lower-binomial ratio strictly decreases for m>=627.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,209)>delta(m)*C(m+1,209), checked for m=627,...,642",
        "conditional_bound": "mu <= max(2^m-D210,3*2^(m-2)) for m>=627, conditional on inherited structural and singleton lemmas.",
        "delta_at_627": delta(627),
        "deficit_at_627": deficit(210, 627),
        "bound_at_627": conditional_bound(627),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 627, "deltas": values, "bound_at_627": result["bound_at_627"]}))

if __name__ == "__main__":
    main()
