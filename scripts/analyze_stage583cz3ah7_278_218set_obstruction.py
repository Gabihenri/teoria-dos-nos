#!/usr/bin/env python3
"""AH.7.278: exact comparison of the 218-set and 217-set deficits."""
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
    return deficit(218, m) - deficit(217, m)

def conditional_bound(m: int) -> int:
    if m < 651:
        raise ValueError("the improved 218-set bound is asserted only for m>=651")
    return max((1 << m) - deficit(218, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(218, 651))
    assert delta(651) > 0
    for m in range(651, 667):
        assert delta(m + 1) * C(m, 217) > delta(m) * C(m + 1, 217)
    return {str(m): delta(m) for m in range(649, 655)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.278",
        "formula": "D218-D217=C(m,218)-C(m,217)-sum_{r=2}^{216}C(m,r)",
        "delta_649_to_654": values,
        "first_positive_threshold": 651,
        "threshold_audit": "delta(m)<0 for every integer 218<=m<=650; delta(651)>0",
        "normalization": "delta(m)/C(m,217)=(m-217)/218-sum_{r=2}^{216} C(m,r)/C(m,217)",
        "monotonicity": "The first term strictly increases and every lower-binomial ratio strictly decreases for m>=651.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,217)>delta(m)*C(m+1,217), checked for m=651,...,666",
        "conditional_bound": "mu <= max(2^m-D218,3*2^(m-2)) for m>=651, conditional on inherited structural and singleton lemmas.",
        "delta_at_651": delta(651),
        "deficit_at_651": deficit(218, 651),
        "bound_at_651": conditional_bound(651),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 651, "deltas": values, "bound_at_651": result["bound_at_651"]}))

if __name__ == "__main__":
    main()
