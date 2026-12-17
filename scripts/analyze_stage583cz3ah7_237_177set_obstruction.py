#!/usr/bin/env python3
"""AH.7.237: exact comparison of the 177-set and 176-set deficits."""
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
    return deficit(177, m) - deficit(176, m)


def conditional_bound(m: int) -> int:
    if m < 528:
        raise ValueError("the improved 177-set bound is asserted only for m>=528")
    return max((1 << m) - deficit(177, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(177, 528))
    assert delta(528) > 0
    for m in range(528, 541):
        assert delta(m + 1) * C(m, 176) > delta(m) * C(m + 1, 176)
    return {str(m): delta(m) for m in range(525, 530)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.237",
        "formula": "D177-D176=C(m,177)-C(m,176)-sum_{r=2}^{175}C(m,r)",
        "delta_525_to_529": values,
        "first_positive_threshold": 528,
        "threshold_audit": "delta(m)<0 for every integer 177<=m<=527; delta(528)>0",
        "monotonicity": "After division by C(m,176), (m-176)/177 increases and every lower-binomial ratio C(m,r)/C(m,176), r<176, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,176)>delta(m)*C(m+1,176), checked for m=528,...,540",
        "conditional_bound": "mu <= max(2^m-D177,3*2^(m-2)) for m>=528, conditional on inherited structural and singleton lemmas.",
        "bound_at_528": conditional_bound(528),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 528, "deltas": values, "bound_at_528": result["bound_at_528"]}))


if __name__ == "__main__":
    main()
