#!/usr/bin/env python3
"""AH.7.234: exact comparison of the 174-set and 173-set deficits."""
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
    return deficit(174, m) - deficit(173, m)


def conditional_bound(m: int) -> int:
    if m < 519:
        raise ValueError("the improved 174-set bound is asserted only for m>=519")
    return max((1 << m) - deficit(174, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(174, 519))
    assert delta(519) > 0
    for m in range(519, 532):
        assert delta(m + 1) * C(m, 173) > delta(m) * C(m + 1, 173)
    return {str(m): delta(m) for m in range(516, 523)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.234",
        "formula": "D174-D173=C(m,174)-C(m,173)-sum_{r=2}^{172}C(m,r)",
        "delta_516_to_522": values,
        "first_positive_threshold": 519,
        "threshold_audit": "delta(m)<0 for every integer 174<=m<=518; delta(519)>0",
        "monotonicity": "After division by C(m,173), (m-173)/174 increases and every lower-binomial ratio C(m,r)/C(m,173), r<173, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,173)>delta(m)*C(m+1,173), checked for m=519,...,531",
        "conditional_bound": "mu <= max(2^m-D174,3*2^(m-2)) for m>=519, conditional on inherited structural and singleton lemmas.",
        "bound_at_519": conditional_bound(519),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 519, "deltas": values, "bound_at_519": result["bound_at_519"]}))


if __name__ == "__main__":
    main()
