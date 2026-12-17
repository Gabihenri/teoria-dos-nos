#!/usr/bin/env python3
"""AH.7.247: exact comparison of the 187-set and 186-set deficits."""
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
    return deficit(187, m) - deficit(186, m)

def conditional_bound(m: int) -> int:
    if m < 558:
        raise ValueError("the improved 187-set bound is asserted only for m>=558")
    return max((1 << m) - deficit(187, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(187, 558))
    assert delta(558) > 0
    for m in range(558, 571):
        assert delta(m + 1) * C(m, 186) > delta(m) * C(m + 1, 186)
    return {str(m): delta(m) for m in range(555, 560)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.247",
        "formula": "D187-D186=C(m,187)-C(m,186)-sum_{r=2}^{185}C(m,r)",
        "delta_555_to_559": values,
        "first_positive_threshold": 558,
        "threshold_audit": "delta(m)<0 for every integer 187<=m<=557; delta(558)>0",
        "monotonicity": "After division by C(m,186), (m-186)/187 increases and every lower-binomial ratio C(m,r)/C(m,186), r<186, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,186)>delta(m)*C(m+1,186), checked for m=558,...,570",
        "conditional_bound": "mu <= max(2^m-D187,3*2^(m-2)) for m>=558, conditional on inherited structural and singleton lemmas.",
        "bound_at_558": conditional_bound(558),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"threshold": 558, "deltas": values, "bound_at_558": result["bound_at_558"]}))

if __name__ == "__main__":
    main()
