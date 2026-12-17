#!/usr/bin/env python3
"""AH.7.262: exact comparison of the 202-set and 201-set deficits."""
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
    return deficit(202, m) - deficit(201, m)


def conditional_bound(m: int) -> int:
    if m < 603:
        raise ValueError("the improved 202-set bound is asserted only for m>=603")
    return max((1 << m) - deficit(202, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(202, 603))
    assert delta(603) > 0
    for m in range(603, 619):
        assert delta(m + 1) * C(m, 201) > delta(m) * C(m + 1, 201)
    return {str(m): delta(m) for m in range(600, 606)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.262",
        "formula": "D202-D201=C(m,202)-C(m,201)-sum_{r=2}^{200}C(m,r)",
        "delta_600_to_605": values,
        "first_positive_threshold": 603,
        "threshold_audit": "delta(m)<0 for every integer 202<=m<=602; delta(603)>0",
        "normalization": "delta(m)/C(m,201)=(m-201)/202-sum_{r=2}^{200} C(m,r)/C(m,201)",
        "monotonicity": "The first term strictly increases; each lower-binomial ratio strictly decreases for m>=603.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,201)>delta(m)*C(m+1,201), checked for m=603,...,618",
        "conditional_bound": "mu <= max(2^m-D202,3*2^(m-2)) for m>=603, conditional on inherited structural and singleton lemmas.",
        "delta_at_603": delta(603),
        "deficit_at_603": deficit(202, 603),
        "bound_at_603": conditional_bound(603),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 603, "deltas": values, "bound_at_603": result["bound_at_603"]}))


if __name__ == "__main__":
    main()
