#!/usr/bin/env python3
"""AH.7.264: exact comparison of the 204-set and 203-set deficits."""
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
    return deficit(204, m) - deficit(203, m)


def conditional_bound(m: int) -> int:
    if m < 609:
        raise ValueError("the improved 204-set bound is asserted only for m>=609")
    return max((1 << m) - deficit(204, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(204, 609))
    assert delta(609) > 0
    for m in range(609, 625):
        assert delta(m + 1) * C(m, 203) > delta(m) * C(m + 1, 203)
    return {str(m): delta(m) for m in range(607, 612)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.264",
        "formula": "D204-D203=C(m,204)-C(m,203)-sum_{r=2}^{202}C(m,r)",
        "delta_607_to_611": values,
        "first_positive_threshold": 609,
        "threshold_audit": "delta(m)<0 for every integer 204<=m<=608; delta(609)>0",
        "normalization": "delta(m)/C(m,203)=(m-203)/204-sum_{r=2}^{202} C(m,r)/C(m,203)",
        "monotonicity": "The first term strictly increases; each lower-binomial ratio strictly decreases for m>=609.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,203)>delta(m)*C(m+1,203), checked for m=609,...,624",
        "conditional_bound": "mu <= max(2^m-D204,3*2^(m-2)) for m>=609, conditional on inherited structural and singleton lemmas.",
        "delta_at_609": delta(609),
        "deficit_at_609": deficit(204, 609),
        "bound_at_609": conditional_bound(609),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 609, "deltas": values, "bound_at_609": result["bound_at_609"]}))


if __name__ == "__main__":
    main()
