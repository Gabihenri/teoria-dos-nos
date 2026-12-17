#!/usr/bin/env python3
"""AH.7.260: exact comparison of the 200-set and 199-set deficits."""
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
    return deficit(200, m) - deficit(199, m)


def conditional_bound(m: int) -> int:
    if m < 597:
        raise ValueError("the improved 200-set bound is asserted only for m>=597")
    return max((1 << m) - deficit(200, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(200, 597))
    assert delta(597) > 0
    for m in range(597, 612):
        assert delta(m + 1) * C(m, 199) > delta(m) * C(m + 1, 199)
    return {str(m): delta(m) for m in range(595, 600)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.260",
        "formula": "D200-D199=C(m,200)-C(m,199)-sum_{r=2}^{198}C(m,r)",
        "delta_595_to_599": values,
        "first_positive_threshold": 597,
        "threshold_audit": "delta(m)<0 for every integer 200<=m<=596; delta(597)>0",
        "normalization": "delta(m)/C(m,199)=(m-199)/200-sum_{r=2}^{198} C(m,r)/C(m,199)",
        "monotonicity": "The first term strictly increases; each lower-binomial ratio strictly decreases for m>=597.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,199)>delta(m)*C(m+1,199), checked for m=597,...,611",
        "conditional_bound": "mu <= max(2^m-D200,3*2^(m-2)) for m>=597, conditional on inherited structural and singleton lemmas.",
        "delta_at_597": delta(597),
        "deficit_at_597": deficit(200, 597),
        "bound_at_597": conditional_bound(597),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 597, "deltas": values, "bound_at_597": result["bound_at_597"]}))


if __name__ == "__main__":
    main()
