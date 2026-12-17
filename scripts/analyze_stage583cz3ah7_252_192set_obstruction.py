#!/usr/bin/env python3
"""AH.7.252: exact comparison of the 192-set and 191-set deficits."""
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
    return deficit(192, m) - deficit(191, m)

def conditional_bound(m: int) -> int:
    if m < 573:
        raise ValueError("the improved 192-set bound is asserted only for m>=573")
    return max((1 << m) - deficit(192, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(192, 573))
    assert delta(573) > 0
    for m in range(573, 586):
        assert delta(m + 1) * C(m, 191) > delta(m) * C(m + 1, 191)
    return {str(m): delta(m) for m in range(570, 575)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.252",
        "formula": "D192-D191=C(m,192)-C(m,191)-sum_{r=2}^{190}C(m,r)",
        "delta_570_to_574": values,
        "first_positive_threshold": 573,
        "threshold_audit": "delta(m)<0 for every integer 192<=m<=572; delta(573)>0",
        "monotonicity": "After division by C(m,191), (m-191)/192 increases and every lower-binomial ratio C(m,r)/C(m,191), r<191, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,191)>delta(m)*C(m+1,191), checked for m=573,...,585",
        "conditional_bound": "mu <= max(2^m-D192,3*2^(m-2)) for m>=573, conditional on inherited structural and singleton lemmas.",
        "bound_at_573": conditional_bound(573),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"threshold": 573, "deltas": values, "bound_at_573": result["bound_at_573"]}))

if __name__ == "__main__":
    main()
