#!/usr/bin/env python3
"""AH.7.242: exact comparison of the 182-set and 181-set deficits."""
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
    return deficit(182, m) - deficit(181, m)


def conditional_bound(m: int) -> int:
    if m < 543:
        raise ValueError("the improved 182-set bound is asserted only for m>=543")
    return max((1 << m) - deficit(182, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(182, 543))
    assert delta(543) > 0
    for m in range(543, 556):
        assert delta(m + 1) * C(m, 181) > delta(m) * C(m + 1, 181)
    return {str(m): delta(m) for m in range(540, 545)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.242",
        "formula": "D182-D181=C(m,182)-C(m,181)-sum_{r=2}^{180}C(m,r)",
        "delta_540_to_544": values,
        "first_positive_threshold": 543,
        "threshold_audit": "delta(m)<0 for every integer 182<=m<=542; delta(543)>0",
        "monotonicity": "After division by C(m,181), (m-181)/182 increases and every lower-binomial ratio C(m,r)/C(m,181), r<181, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,181)>delta(m)*C(m+1,181), checked for m=543,...,555",
        "conditional_bound": "mu <= max(2^m-D182,3*2^(m-2)) for m>=543, conditional on inherited structural and singleton lemmas.",
        "bound_at_543": conditional_bound(543),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"threshold": 543, "deltas": values, "bound_at_543": result["bound_at_543"]}))


if __name__ == "__main__":
    main()
