#!/usr/bin/env python3
"""AH.7.258: exact comparison of the 198-set and 197-set deficits."""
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
    return deficit(198, m) - deficit(197, m)


def conditional_bound(m: int) -> int:
    if m < 591:
        raise ValueError("the improved 198-set bound is asserted only for m>=591")
    return max((1 << m) - deficit(198, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(198, 591))
    assert delta(591) > 0
    # Exact cross-multiplication of the normalized monotonicity identity.
    for m in range(591, 606):
        assert delta(m + 1) * C(m, 197) > delta(m) * C(m + 1, 197)
    return {str(m): delta(m) for m in range(589, 594)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.258",
        "formula": "D198-D197=C(m,198)-C(m,197)-sum_{r=2}^{196}C(m,r)",
        "delta_589_to_593": values,
        "first_positive_threshold": 591,
        "threshold_audit": "delta(m)<0 for every integer 198<=m<=590; delta(591)>0",
        "normalization": "delta(m)/C(m,197)=(m-197)/198-sum_{r=2}^{196} C(m,r)/C(m,197)",
        "monotonicity": "The first term strictly increases; each lower-binomial ratio strictly decreases for m>=591.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,197)>delta(m)*C(m+1,197), checked for m=591,...,605",
        "conditional_bound": "mu <= max(2^m-D198,3*2^(m-2)) for m>=591, conditional on inherited structural and singleton lemmas.",
        "deficit_at_591": deficit(198, 591),
        "bound_at_591": conditional_bound(591),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 591, "deltas": values, "bound_at_591": result["bound_at_591"]}))


if __name__ == "__main__":
    main()
