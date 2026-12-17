#!/usr/bin/env python3
"""AH.7.249: exact comparison of the 189-set and 188-set deficits."""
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
    return deficit(189, m) - deficit(188, m)

def conditional_bound(m: int) -> int:
    if m < 564:
        raise ValueError("the improved 189-set bound is asserted only for m>=564")
    return max((1 << m) - deficit(189, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(189, 564))
    assert delta(564) > 0
    for m in range(564, 577):
        assert delta(m + 1) * C(m, 188) > delta(m) * C(m + 1, 188)
    return {str(m): delta(m) for m in range(561, 566)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.249",
        "formula": "D189-D188=C(m,189)-C(m,188)-sum_{r=2}^{187}C(m,r)",
        "delta_561_to_565": values,
        "first_positive_threshold": 564,
        "threshold_audit": "delta(m)<0 for every integer 189<=m<=563; delta(564)>0",
        "monotonicity": "After division by C(m,188), (m-188)/189 increases and every lower-binomial ratio C(m,r)/C(m,188), r<188, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,188)>delta(m)*C(m+1,188), checked for m=564,...,576",
        "conditional_bound": "mu <= max(2^m-D189,3*2^(m-2)) for m>=564, conditional on inherited structural and singleton lemmas.",
        "bound_at_564": conditional_bound(564),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"threshold": 564, "deltas": values, "bound_at_564": result["bound_at_564"]}))

if __name__ == "__main__":
    main()
