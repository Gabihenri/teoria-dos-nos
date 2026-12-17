#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m: int, k: int) -> int:
    return comb(m, k) if m >= k >= 0 else 0

def deficit(k: int, m: int) -> int:
    return C(m, k) - sum((k - 1 - r) * C(m, r) for r in range(2, k - 1))

def delta(m: int) -> int:
    return deficit(194, m) - deficit(193, m)

def conditional_bound(m: int) -> int:
    if m < 579:
        raise ValueError("the improved 194-set bound is asserted only for m>=579")
    return max((1 << m) - deficit(194, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(194, 579))
    assert delta(579) > 0
    for m in range(579, 592):
        assert delta(m + 1) * C(m, 193) > delta(m) * C(m + 1, 193)
    return {str(m): delta(m) for m in range(577, 582)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.254",
        "formula": "D194-D193=C(m,194)-C(m,193)-sum_{r=2}^{192}C(m,r)",
        "delta_577_to_581": values,
        "first_positive_threshold": 579,
        "threshold_audit": "delta(m)<0 for every integer 194<=m<=578; delta(579)>0",
        "monotonicity": "Normalize by C(m,193): (m-193)/194 increases and every lower-binomial ratio with r<193 decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,193)>delta(m)*C(m+1,193), checked for m=579,...,591",
        "conditional_bound": "mu <= max(2^m-D194,3*2^(m-2)) for m>=579, conditional on inherited structural and singleton lemmas.",
        "bound_at_579": conditional_bound(579),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 579, "deltas": values, "bound_at_579": result["bound_at_579"]}))

if __name__ == "__main__":
    main()
