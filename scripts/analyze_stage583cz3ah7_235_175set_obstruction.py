#!/usr/bin/env python3
"""AH.7.235: exact comparison of the 175-set and 174-set deficits."""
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
    return deficit(175, m) - deficit(174, m)


def conditional_bound(m: int) -> int:
    if m < 522:
        raise ValueError("the improved 175-set bound is asserted only for m>=522")
    return max((1 << m) - deficit(175, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(175, 522))
    assert delta(522) > 0
    for m in range(522, 535):
        assert delta(m + 1) * C(m, 174) > delta(m) * C(m + 1, 174)
    return {str(m): delta(m) for m in range(519, 526)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.235",
        "formula": "D175-D174=C(m,175)-C(m,174)-sum_{r=2}^{173}C(m,r)",
        "delta_519_to_525": values,
        "first_positive_threshold": 522,
        "threshold_audit": "delta(m)<0 for every integer 175<=m<=521; delta(522)>0",
        "monotonicity": "After division by C(m,174), (m-174)/175 increases and every lower-binomial ratio C(m,r)/C(m,174), r<174, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,174)>delta(m)*C(m+1,174), checked for m=522,...,534",
        "conditional_bound": "mu <= max(2^m-D175,3*2^(m-2)) for m>=522, conditional on inherited structural and singleton lemmas.",
        "bound_at_522": conditional_bound(522),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 522, "deltas": values, "bound_at_522": result["bound_at_522"]}))


if __name__ == "__main__":
    main()
