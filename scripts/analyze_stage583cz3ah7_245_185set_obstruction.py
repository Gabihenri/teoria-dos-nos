#!/usr/bin/env python3
"""AH.7.245: exact comparison of the 185-set and 184-set deficits."""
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
    return deficit(185, m) - deficit(184, m)


def conditional_bound(m: int) -> int:
    if m < 552:
        raise ValueError("the improved 185-set bound is asserted only for m>=552")
    return max((1 << m) - deficit(185, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(185, 552))
    assert delta(552) > 0
    for m in range(552, 565):
        assert delta(m + 1) * C(m, 184) > delta(m) * C(m + 1, 184)
    return {str(m): delta(m) for m in range(549, 554)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.245",
        "formula": "D185-D184=C(m,185)-C(m,184)-sum_{r=2}^{183}C(m,r)",
        "delta_549_to_553": values,
        "first_positive_threshold": 552,
        "threshold_audit": "delta(m)<0 for every integer 185<=m<=551; delta(552)>0",
        "monotonicity": "After division by C(m,184), (m-184)/185 increases and every lower-binomial ratio C(m,r)/C(m,184), r<184, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,184)>delta(m)*C(m+1,184), checked for m=552,...,564",
        "conditional_bound": "mu <= max(2^m-D185,3*2^(m-2)) for m>=552, conditional on inherited structural and singleton lemmas.",
        "bound_at_552": conditional_bound(552),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({"threshold": 552, "deltas": values, "bound_at_552": result["bound_at_552"]}))


if __name__ == "__main__":
    main()
