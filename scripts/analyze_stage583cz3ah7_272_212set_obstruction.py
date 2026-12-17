#!/usr/bin/env python3
"""AH.7.272: exact comparison of the 212-set and 211-set deficits."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m: int, k: int) -> int:
    return comb(m, k) if m >= k >= 0 else 0

def deficit(k: int, m: int) -> int:
    return C(m, k) - sum((k - 1 - r) * C(m, r) for r in range(2, k - 1))

def delta(m: int) -> int:
    return deficit(212, m) - deficit(211, m)

def conditional_bound(m: int) -> int:
    if m < 633:
        raise ValueError("the improved 212-set bound is asserted only for m>=633")
    return max((1 << m) - deficit(212, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(212, 633))
    assert delta(633) > 0
    for m in range(633, 649):
        assert delta(m + 1) * C(m, 211) > delta(m) * C(m + 1, 211)
    return {str(m): delta(m) for m in range(631, 636)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.272",
        "formula": "D212-D211=C(m,212)-C(m,211)-sum_{r=2}^{210}C(m,r)",
        "delta_631_to_635": values,
        "first_positive_threshold": 633,
        "threshold_audit": "delta(m)<0 for every integer 212<=m<=632; delta(633)>0",
        "normalization": "delta(m)/C(m,211)=(m-210)/212-sum_{r=2}^{210} C(m,r)/C(m,211)",
        "monotonicity": "The first term strictly increases and every lower-binomial ratio strictly decreases for m>=633.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,211)>delta(m)*C(m+1,211), checked for m=633,...,648",
        "conditional_bound": "mu <= max(2^m-D212,3*2^(m-2)) for m>=633, conditional on inherited structural and singleton lemmas.",
        "delta_at_633": delta(633),
        "deficit_at_633": deficit(212, 633),
        "bound_at_633": conditional_bound(633),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 633, "deltas": values, "bound_at_633": result["bound_at_633"]}))

if __name__ == "__main__":
    main()
