#!/usr/bin/env python3
"""AH.7.255: exact comparison of the 195-set and 194-set deficits."""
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
    return deficit(195, m) - deficit(194, m)


def conditional_bound(m: int) -> int:
    if m < 582:
        raise ValueError("the improved 195-set bound is asserted only for m>=582")
    return max((1 << m) - deficit(195, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(195, 582))
    assert delta(582) > 0
    for m in range(582, 595):
        assert delta(m + 1) * C(m, 194) > delta(m) * C(m + 1, 194)
    return {str(m): delta(m) for m in range(580, 585)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.255",
        "formula": "D195-D194=C(m,195)-C(m,194)-sum_{r=2}^{193}C(m,r)",
        "delta_580_to_584": values,
        "first_positive_threshold": 582,
        "threshold_audit": "delta(m)<0 for every integer 195<=m<=581; delta(582)>0",
        "monotonicity": "Normalize by C(m,194): (m-194)/195 increases and every lower-binomial ratio C(m,r)/C(m,194), r<194, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,194)>delta(m)*C(m+1,194), checked for m=582,...,594",
        "conditional_bound": "mu <= max(2^m-D195,3*2^(m-2)) for m>=582, conditional on inherited structural and singleton lemmas.",
        "bound_at_582": conditional_bound(582),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 582, "deltas": values, "bound_at_582": result["bound_at_582"]}))


if __name__ == "__main__":
    main()
