#!/usr/bin/env python3
"""AH.7.248: exact comparison of the 188-set and 187-set deficits."""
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
    return deficit(188, m) - deficit(187, m)

def conditional_bound(m: int) -> int:
    if m < 561:
        raise ValueError("the improved 188-set bound is asserted only for m>=561")
    return max((1 << m) - deficit(188, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(188, 561))
    assert delta(561) > 0
    for m in range(561, 574):
        assert delta(m + 1) * C(m, 187) > delta(m) * C(m + 1, 187)
    return {str(m): delta(m) for m in range(558, 563)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.248",
        "formula": "D188-D187=C(m,188)-C(m,187)-sum_{r=2}^{186}C(m,r)",
        "delta_558_to_562": values,
        "first_positive_threshold": 561,
        "threshold_audit": "delta(m)<0 for every integer 188<=m<=560; delta(561)>0",
        "monotonicity": "After division by C(m,187), (m-187)/188 increases and every lower-binomial ratio C(m,r)/C(m,187), r<187, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,187)>delta(m)*C(m+1,187), checked for m=561,...,573",
        "conditional_bound": "mu <= max(2^m-D188,3*2^(m-2)) for m>=561, conditional on inherited structural and singleton lemmas.",
        "bound_at_561": conditional_bound(561),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"threshold": 561, "deltas": values, "bound_at_561": result["bound_at_561"]}))

if __name__ == "__main__":
    main()
