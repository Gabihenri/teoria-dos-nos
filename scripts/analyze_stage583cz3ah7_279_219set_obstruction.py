#!/usr/bin/env python3
"""AH.7.279: exact comparison of the 219-set and 218-set deficits."""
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
    return deficit(219, m) - deficit(218, m)

def conditional_bound(m: int) -> int:
    if m < 654:
        raise ValueError("the improved 219-set bound is asserted only for m>=654")
    return max((1 << m) - deficit(219, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(219, 654))
    assert delta(654) > 0
    for m in range(654, 670):
        assert delta(m + 1) * C(m, 218) > delta(m) * C(m + 1, 218)
    return {str(m): delta(m) for m in range(649, 656)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.279",
        "formula": "D219-D218=C(m,219)-C(m,218)-sum_{r=2}^{217}C(m,r)",
        "delta_649_to_655": values,
        "first_positive_threshold": 654,
        "threshold_audit": "delta(m)<0 for every integer 219<=m<=653; delta(654)>0",
        "normalization": "delta(m)/C(m,218)=(m-218)/219-sum_{r=2}^{217} C(m,r)/C(m,218)",
        "monotonicity": "The first term strictly increases and every lower-binomial ratio strictly decreases for m>=654.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,218)>delta(m)*C(m+1,218), checked for m=654,...,669",
        "conditional_bound": "mu <= max(2^m-D219,3*2^(m-2)) for m>=654, conditional on inherited structural and singleton lemmas.",
        "delta_at_654": delta(654),
        "deficit_at_654": deficit(219, 654),
        "bound_at_654": conditional_bound(654),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 654, "deltas": values, "bound_at_654": result["bound_at_654"]}))

if __name__ == "__main__":
    main()
