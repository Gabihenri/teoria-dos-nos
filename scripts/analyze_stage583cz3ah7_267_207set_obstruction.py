#!/usr/bin/env python3
"""AH.7.267: exact comparison of the 207-set and 206-set deficits."""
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
    return deficit(207, m) - deficit(206, m)

def conditional_bound(m: int) -> int:
    if m < 618:
        raise ValueError("the improved 207-set bound is asserted only for m>=618")
    return max((1 << m) - deficit(207, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(207, 618))
    assert delta(618) > 0
    for m in range(618, 634):
        assert delta(m + 1) * C(m, 206) > delta(m) * C(m + 1, 206)
    return {str(m): delta(m) for m in range(616, 621)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.267",
        "formula": "D207-D206=C(m,207)-C(m,206)-sum_{r=2}^{205}C(m,r)",
        "delta_616_to_620": values,
        "first_positive_threshold": 618,
        "threshold_audit": "delta(m)<0 for every integer 207<=m<=617; delta(618)>0",
        "normalization": "delta(m)/C(m,206)=(m-206)/207-sum_{r=2}^{205} C(m,r)/C(m,206)",
        "monotonicity": "The first term strictly increases and every lower-binomial ratio strictly decreases for m>=618.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,206)>delta(m)*C(m+1,206), checked for m=618,...,633",
        "conditional_bound": "mu <= max(2^m-D207,3*2^(m-2)) for m>=618, conditional on inherited structural and singleton lemmas.",
        "delta_at_618": delta(618),
        "deficit_at_618": deficit(207, 618),
        "bound_at_618": conditional_bound(618),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 618, "deltas": values, "bound_at_618": result["bound_at_618"]}))

if __name__ == "__main__":
    main()
