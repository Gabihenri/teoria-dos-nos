#!/usr/bin/env python3
"""AH.7.261: exact comparison of the 201-set and 200-set deficits."""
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
    return deficit(201, m) - deficit(200, m)


def conditional_bound(m: int) -> int:
    if m < 600:
        raise ValueError("the improved 201-set bound is asserted only for m>=600")
    return max((1 << m) - deficit(201, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(201, 600))
    assert delta(600) > 0
    for m in range(600, 616):
        assert delta(m + 1) * C(m, 200) > delta(m) * C(m + 1, 200)
    return {str(m): delta(m) for m in range(598, 603)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.261",
        "formula": "D201-D200=C(m,201)-C(m,200)-sum_{r=2}^{199}C(m,r)",
        "delta_598_to_602": values,
        "first_positive_threshold": 600,
        "threshold_audit": "delta(m)<0 for every integer 201<=m<=599; delta(600)>0",
        "normalization": "delta(m)/C(m,200)=(m-200)/201-sum_{r=2}^{199} C(m,r)/C(m,200)",
        "monotonicity": "The first term strictly increases; each lower-binomial ratio strictly decreases for m>=600.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,200)>delta(m)*C(m+1,200), checked for m=600,...,615",
        "conditional_bound": "mu <= max(2^m-D201,3*2^(m-2)) for m>=600, conditional on inherited structural and singleton lemmas.",
        "delta_at_600": delta(600),
        "deficit_at_600": deficit(201, 600),
        "bound_at_600": conditional_bound(600),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 600, "deltas": values, "bound_at_600": result["bound_at_600"]}))


if __name__ == "__main__":
    main()
