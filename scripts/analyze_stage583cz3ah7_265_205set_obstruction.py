#!/usr/bin/env python3
"""AH.7.265: exact comparison of the 205-set and 204-set deficits."""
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
    return deficit(205, m) - deficit(204, m)


def conditional_bound(m: int) -> int:
    if m < 612:
        raise ValueError("the improved 205-set bound is asserted only for m>=612")
    return max((1 << m) - deficit(205, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(205, 612))
    assert delta(612) > 0
    for m in range(612, 628):
        assert delta(m + 1) * C(m, 204) > delta(m) * C(m + 1, 204)
    return {str(m): delta(m) for m in range(610, 615)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.265",
        "formula": "D205-D204=C(m,205)-C(m,204)-sum_{r=2}^{203}C(m,r)",
        "delta_610_to_614": values,
        "first_positive_threshold": 612,
        "threshold_audit": "delta(m)<0 for every integer 205<=m<=611; delta(612)>0",
        "normalization": "delta(m)/C(m,204)=(m-204)/205-sum_{r=2}^{203} C(m,r)/C(m,204)",
        "monotonicity": "The first term strictly increases; each lower-binomial ratio strictly decreases for m>=612.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,204)>delta(m)*C(m+1,204), checked for m=612,...,627",
        "conditional_bound": "mu <= max(2^m-D205,3*2^(m-2)) for m>=612, conditional on inherited structural and singleton lemmas.",
        "delta_at_612": delta(612),
        "deficit_at_612": deficit(205, 612),
        "bound_at_612": conditional_bound(612),
        "scope": "exact integer arithmetic and finite implementation checks only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 612, "deltas": values, "bound_at_612": result["bound_at_612"]}))


if __name__ == "__main__":
    main()
