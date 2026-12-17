#!/usr/bin/env python3
"""AH.7.263: exact comparison of the 203-set and 202-set deficits."""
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
    return deficit(203, m) - deficit(202, m)


def conditional_bound(m: int) -> int:
    if m < 606:
        raise ValueError("the improved 203-set bound is asserted only for m>=606")
    return max((1 << m) - deficit(203, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(203, 606))
    assert delta(606) > 0
    for m in range(606, 622):
        assert delta(m + 1) * C(m, 202) > delta(m) * C(m + 1, 202)
    return {str(m): delta(m) for m in range(604, 609)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.263",
        "formula": "D203-D202=C(m,203)-C(m,202)-sum_{r=2}^{201}C(m,r)",
        "delta_604_to_608": values,
        "first_positive_threshold": 606,
        "threshold_audit": "delta(m)<0 for every integer 203<=m<=605; delta(606)>0",
        "normalization": "delta(m)/C(m,202)=(m-202)/203-sum_{r=2}^{201} C(m,r)/C(m,202)",
        "monotonicity": "The first term strictly increases; each lower-binomial ratio strictly decreases for m>=606.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,202)>delta(m)*C(m+1,202), checked for m=606,...,621",
        "conditional_bound": "mu <= max(2^m-D203,3*2^(m-2)) for m>=606, conditional on inherited structural and singleton lemmas.",
        "delta_at_606": delta(606),
        "deficit_at_606": deficit(203, 606),
        "bound_at_606": conditional_bound(606),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 606, "deltas": values, "bound_at_606": result["bound_at_606"]}))


if __name__ == "__main__":
    main()
