#!/usr/bin/env python3
"""AH.7.273: exact comparison of the 213-set and 212-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m: int, k: int) -> int:
    return comb(m, k) if m >= k >= 0 else 0

def deficit(k: int, m: int) -> int:
    return C(m, k) - sum((k - 1 - r) * C(m, r) for r in range(2, k - 1))

def delta(m: int) -> int:
    return deficit(213, m) - deficit(212, m)

def conditional_bound(m: int) -> int:
    if m < 636:
        raise ValueError("the improved 213-set bound is asserted only for m>=636")
    return max((1 << m) - deficit(213, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(213, 636))
    assert delta(636) > 0
    for m in range(636, 652):
        assert delta(m + 1) * C(m, 212) > delta(m) * C(m + 1, 212)
    return {str(m): delta(m) for m in range(634, 639)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.273",
        "formula": "D213-D212=C(m,213)-C(m,212)-sum_{r=2}^{211}C(m,r)",
        "delta_634_to_638": values,
        "first_positive_threshold": 636,
        "threshold_audit": "delta(m)<0 for every integer 213<=m<=635; delta(636)>0",
        "normalization": "delta(m)/C(m,212)=(m-211)/213-sum_{r=2}^{211} C(m,r)/C(m,212)",
        "monotonicity": "The first term strictly increases and every lower-binomial ratio strictly decreases for m>=636.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,212)>delta(m)*C(m+1,212), checked for m=636,...,651",
        "conditional_bound": "mu <= max(2^m-D213,3*2^(m-2)) for m>=636, conditional on inherited structural and singleton lemmas.",
        "delta_at_636": delta(636),
        "deficit_at_636": deficit(213, 636),
        "bound_at_636": conditional_bound(636),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 636, "deltas": values, "bound_at_636": result["bound_at_636"]}))

if __name__ == "__main__":
    main()
