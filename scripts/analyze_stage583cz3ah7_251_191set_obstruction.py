#!/usr/bin/env python3
"""AH.7.251: exact comparison of the 191-set and 190-set deficits."""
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
    return deficit(191, m) - deficit(190, m)

def conditional_bound(m: int) -> int:
    if m < 570:
        raise ValueError("the improved 191-set bound is asserted only for m>=570")
    return max((1 << m) - deficit(191, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(191, 570))
    assert delta(570) > 0
    for m in range(570, 583):
        assert delta(m + 1) * C(m, 190) > delta(m) * C(m + 1, 190)
    return {str(m): delta(m) for m in range(567, 572)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.251",
        "formula": "D191-D190=C(m,191)-C(m,190)-sum_{r=2}^{189}C(m,r)",
        "delta_567_to_571": values,
        "first_positive_threshold": 570,
        "threshold_audit": "delta(m)<0 for every integer 191<=m<=569; delta(570)>0",
        "monotonicity": "After division by C(m,190), (m-190)/191 increases and every lower-binomial ratio C(m,r)/C(m,190), r<190, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,190)>delta(m)*C(m+1,190), checked for m=570,...,582",
        "conditional_bound": "mu <= max(2^m-D191,3*2^(m-2)) for m>=570, conditional on inherited structural and singleton lemmas.",
        "bound_at_570": conditional_bound(570),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"threshold": 570, "deltas": values, "bound_at_570": result["bound_at_570"]}))

if __name__ == "__main__":
    main()
