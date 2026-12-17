#!/usr/bin/env python3
"""AH.7.256: exact comparison of the 196-set and 195-set deficits."""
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
    return deficit(196, m) - deficit(195, m)


def conditional_bound(m: int) -> int:
    if m < 585:
        raise ValueError("the improved 196-set bound is asserted only for m>=585")
    return max((1 << m) - deficit(196, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(196, 585))
    assert delta(585) > 0
    # Exact cross-multiplication of the normalized monotonicity identity.
    for m in range(585, 600):
        assert delta(m + 1) * C(m, 195) > delta(m) * C(m + 1, 195)
    return {str(m): delta(m) for m in range(583, 588)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.256",
        "formula": "D196-D195=C(m,196)-C(m,195)-sum_{r=2}^{194}C(m,r)",
        "delta_583_to_587": values,
        "first_positive_threshold": 585,
        "threshold_audit": "delta(m)<0 for every integer 196<=m<=584; delta(585)>0",
        "normalization": "delta(m)/C(m,195)=(m-195)/196-sum_{r=2}^{194} C(m,r)/C(m,195)",
        "monotonicity": "The first term strictly increases; each lower-binomial ratio strictly decreases for m>=585.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,195)>delta(m)*C(m+1,195), checked for m=585,...,599",
        "conditional_bound": "mu <= max(2^m-D196,3*2^(m-2)) for m>=585, conditional on inherited structural and singleton lemmas.",
        "bound_at_585": conditional_bound(585),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 585, "deltas": values, "bound_at_585": result["bound_at_585"]}))


if __name__ == "__main__":
    main()
