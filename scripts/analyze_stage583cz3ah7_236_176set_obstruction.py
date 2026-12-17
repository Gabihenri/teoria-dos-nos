#!/usr/bin/env python3
"""AH.7.236: exact comparison of the 176-set and 175-set deficits."""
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
    return deficit(176, m) - deficit(175, m)


def conditional_bound(m: int) -> int:
    if m < 525:
        raise ValueError("the improved 176-set bound is asserted only for m>=525")
    return max((1 << m) - deficit(176, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(176, 525))
    assert delta(525) > 0
    for m in range(525, 538):
        assert delta(m + 1) * C(m, 175) > delta(m) * C(m + 1, 175)
    return {str(m): delta(m) for m in range(522, 527)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.236",
        "formula": "D176-D175=C(m,176)-C(m,175)-sum_{r=2}^{174}C(m,r)",
        "delta_522_to_526": values,
        "first_positive_threshold": 525,
        "threshold_audit": "delta(m)<0 for every integer 176<=m<=524; delta(525)>0",
        "monotonicity": "After division by C(m,175), (m-175)/176 increases and every lower-binomial ratio C(m,r)/C(m,175), r<175, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,175)>delta(m)*C(m+1,175), checked for m=525,...,537",
        "conditional_bound": "mu <= max(2^m-D176,3*2^(m-2)) for m>=525, conditional on inherited structural and singleton lemmas.",
        "bound_at_525": conditional_bound(525),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 525, "deltas": values, "bound_at_525": result["bound_at_525"]}))


if __name__ == "__main__":
    main()
