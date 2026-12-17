#!/usr/bin/env python3
"""AH.7.241: exact comparison of the 181-set and 180-set deficits."""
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
    return deficit(181, m) - deficit(180, m)


def conditional_bound(m: int) -> int:
    if m < 540:
        raise ValueError("the improved 181-set bound is asserted only for m>=540")
    return max((1 << m) - deficit(181, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(181, 540))
    assert delta(540) > 0
    for m in range(540, 553):
        assert delta(m + 1) * C(m, 180) > delta(m) * C(m + 1, 180)
    return {str(m): delta(m) for m in range(537, 542)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.241",
        "formula": "D181-D180=C(m,181)-C(m,180)-sum_{r=2}^{179}C(m,r)",
        "delta_537_to_541": values,
        "first_positive_threshold": 540,
        "threshold_audit": "delta(m)<0 for every integer 181<=m<=539; delta(540)>0",
        "monotonicity": "After division by C(m,180), (m-180)/181 increases and every lower-binomial ratio C(m,r)/C(m,180), r<180, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,180)>delta(m)*C(m+1,180), checked for m=540,...,552",
        "conditional_bound": "mu <= max(2^m-D181,3*2^(m-2)) for m>=540, conditional on inherited structural and singleton lemmas.",
        "bound_at_540": conditional_bound(540),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 540, "deltas": values, "bound_at_540": result["bound_at_540"]}))


if __name__ == "__main__":
    main()
