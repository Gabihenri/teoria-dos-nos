#!/usr/bin/env python3
"""AH.7.277: exact comparison of the 217-set and 216-set deficits."""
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
    return deficit(217, m) - deficit(216, m)

def conditional_bound(m: int) -> int:
    if m < 648:
        raise ValueError("the improved 217-set bound is asserted only for m>=648")
    return max((1 << m) - deficit(217, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(217, 648))
    assert delta(648) > 0
    for m in range(648, 664):
        assert delta(m + 1) * C(m, 216) > delta(m) * C(m + 1, 216)
    return {str(m): delta(m) for m in range(646, 651)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.277",
        "formula": "D217-D216=C(m,217)-C(m,216)-sum_{r=2}^{215}C(m,r)",
        "delta_646_to_650": values,
        "first_positive_threshold": 648,
        "threshold_audit": "delta(m)<0 for every integer 217<=m<=647; delta(648)>0",
        "normalization": "delta(m)/C(m,216)=(m-216)/217-sum_{r=2}^{215} C(m,r)/C(m,216)",
        "monotonicity": "The first term strictly increases and every lower-binomial ratio strictly decreases for m>=648.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,216)>delta(m)*C(m+1,216), checked for m=648,...,663",
        "conditional_bound": "mu <= max(2^m-D217,3*2^(m-2)) for m>=648, conditional on inherited structural and singleton lemmas.",
        "delta_at_648": delta(648),
        "deficit_at_648": deficit(217, 648),
        "bound_at_648": conditional_bound(648),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 648, "deltas": values, "bound_at_648": result["bound_at_648"]}))

if __name__ == "__main__":
    main()
