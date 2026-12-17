#!/usr/bin/env python3
"""AH.7.269: exact comparison of the 209-set and 208-set deficits."""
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
    return deficit(209, m) - deficit(208, m)

def conditional_bound(m: int) -> int:
    if m < 624:
        raise ValueError("the improved 209-set bound is asserted only for m>=624")
    return max((1 << m) - deficit(209, m), 3 * (1 << (m - 2)))

def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(209, 624))
    assert delta(624) > 0
    for m in range(624, 640):
        assert delta(m + 1) * C(m, 208) > delta(m) * C(m + 1, 208)
    return {str(m): delta(m) for m in range(622, 627)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.269",
        "formula": "D209-D208=C(m,209)-C(m,208)-sum_{r=2}^{207}C(m,r)",
        "delta_622_to_626": values,
        "first_positive_threshold": 624,
        "threshold_audit": "delta(m)<0 for every integer 209<=m<=623; delta(624)>0",
        "normalization": "delta(m)/C(m,208)=(m-208)/209-sum_{r=2}^{207} C(m,r)/C(m,208)",
        "monotonicity": "The first term strictly increases and every lower-binomial ratio strictly decreases for m>=624.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,208)>delta(m)*C(m+1,208), checked for m=624,...,639",
        "conditional_bound": "mu <= max(2^m-D209,3*2^(m-2)) for m>=624, conditional on inherited structural and singleton lemmas.",
        "delta_at_624": delta(624),
        "deficit_at_624": deficit(209, 624),
        "bound_at_624": conditional_bound(624),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 624, "deltas": values, "bound_at_624": result["bound_at_624"]}))

if __name__ == "__main__":
    main()
