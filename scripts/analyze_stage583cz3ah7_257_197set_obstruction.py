#!/usr/bin/env python3
"""AH.7.257: exact comparison of the 197-set and 196-set deficits."""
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
    return deficit(197, m) - deficit(196, m)


def conditional_bound(m: int) -> int:
    if m < 588:
        raise ValueError("the improved 197-set bound is asserted only for m>=588")
    return max((1 << m) - deficit(197, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(197, 588))
    assert delta(588) > 0
    # Exact cross-multiplication of the normalized monotonicity identity.
    for m in range(588, 603):
        assert delta(m + 1) * C(m, 196) > delta(m) * C(m + 1, 196)
    return {str(m): delta(m) for m in range(586, 591)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.257",
        "formula": "D197-D196=C(m,197)-C(m,196)-sum_{r=2}^{195}C(m,r)",
        "delta_586_to_590": values,
        "first_positive_threshold": 588,
        "threshold_audit": "delta(m)<0 for every integer 197<=m<=587; delta(588)>0",
        "normalization": "delta(m)/C(m,196)=(m-196)/197-sum_{r=2}^{195} C(m,r)/C(m,196)",
        "monotonicity": "The first term strictly increases; each lower-binomial ratio strictly decreases for m>=588.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,196)>delta(m)*C(m+1,196), checked for m=588,...,602",
        "conditional_bound": "mu <= max(2^m-D197,3*2^(m-2)) for m>=588, conditional on inherited structural and singleton lemmas.",
        "deficit_at_588": deficit(197, 588),
        "bound_at_588": conditional_bound(588),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 588, "deltas": values, "bound_at_588": result["bound_at_588"]}))


if __name__ == "__main__":
    main()
