#!/usr/bin/env python3
"""AH.7.238: exact comparison of the 178-set and 177-set deficits."""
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
    return deficit(178, m) - deficit(177, m)


def conditional_bound(m: int) -> int:
    if m < 531:
        raise ValueError("the improved 178-set bound is asserted only for m>=531")
    return max((1 << m) - deficit(178, m), 3 * (1 << (m - 2)))


def audit() -> dict[str, int]:
    assert all(delta(m) < 0 for m in range(178, 531))
    assert delta(531) > 0
    for m in range(531, 544):
        assert delta(m + 1) * C(m, 177) > delta(m) * C(m + 1, 177)
    return {str(m): delta(m) for m in range(528, 533)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    values = audit()
    result = {
        "stage": "AH.7.238",
        "formula": "D178-D177=C(m,178)-C(m,177)-sum_{r=2}^{176}C(m,r)",
        "delta_528_to_532": values,
        "first_positive_threshold": 531,
        "threshold_audit": "delta(m)<0 for every integer 178<=m<=530; delta(531)>0",
        "monotonicity": "After division by C(m,177), (m-177)/178 increases and every lower-binomial ratio C(m,r)/C(m,177), r<177, strictly decreases.",
        "monotonicity_cross_multiplication": "delta(m+1)*C(m,177)>delta(m)*C(m+1,177), checked for m=531,...,543",
        "conditional_bound": "mu <= max(2^m-D178,3*2^(m-2)) for m>=531, conditional on inherited structural and singleton lemmas.",
        "bound_at_531": conditional_bound(531),
        "scope": "exact integer arithmetic and threshold comparison only; no proof of structural lemma extension, sharpness, optimality, attainability, or novelty"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"threshold": 531, "deltas": values, "bound_at_531": result["bound_at_531"]}))


if __name__ == "__main__":
    main()
