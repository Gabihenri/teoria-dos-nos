#!/usr/bin/env python3
"""Analytic/numeric checks for an explicit projected Reidemeister-III family.

The checker supplements the proof recorded in AH.7.603. It is not an
image-transcription tool and does not certify the Carmi--Cohen G2 figure.
"""
from __future__ import annotations
from math import sqrt
from typing import Dict


def crossing_positions(lam: float) -> Dict[str, float]:
    """Return x-coordinates of AB, AC, BC projected crossings."""
    if lam == 0:
        return {"AB": 0.0, "AC": 0.0, "BC": 0.0}
    return {
        "AB": 0.0,
        "AC": lam / (sqrt(1.0 + lam * lam) + 1.0),
        "BC": 2.0 * lam / (1.0 + sqrt(1.0 + 4.0 * lam * lam)),
    }


def endpoint_coordinates() -> dict[str, tuple[tuple[int, float], tuple[int, float]]]:
    """Projected endpoints; independent of lambda because 1-x^2 vanishes."""
    return {
        "A": ((-1, 0.0), (1, 0.0)),
        "B": ((-1, -1.0), (1, 1.0)),
        "C": ((-1, -2.0), (1, 2.0)),
    }


def validate_family_parameter(lam: float) -> list[str]:
    errors: list[str] = []
    if not (-0.25 < lam < 0.25):
        return ["parameter must satisfy -1/4 < lambda < 1/4"]
    pos = crossing_positions(lam)
    if lam == 0:
        if len(set(pos.values())) != 1:
            errors.append("lambda=0 must be the projected triple point")
        return errors
    if len(set(pos.values())) != 3:
        errors.append("the three pairwise projected crossings must be distinct")
    if not all(-1.0 < pos[pair] < 1.0 for pair in ("AC", "BC")):
        errors.append("AC and BC crossings must lie in the interior of the parameter interval")
    if lam > 0 and not (pos["AB"] < pos["AC"] < pos["BC"]):
        errors.append("for lambda>0 the crossing order must be AB, AC, BC")
    if lam < 0 and not (pos["BC"] < pos["AC"] < pos["AB"]):
        errors.append("for lambda<0 the crossing order must be BC, AC, AB")
    # Slopes in projection: A'=0, B'=1, C'=2+2 lambda x.
    for pair, x in (("AC", pos["AC"]), ("BC", pos["BC"])):
        slope_c = 2.0 + 2.0 * lam * x
        if pair == "AC" and abs(slope_c) < 1e-12:
            errors.append("AC crossing is not transverse")
        if pair == "BC" and abs(slope_c - 1.0) < 1e-12:
            errors.append("BC crossing is not transverse")
    # For every x in [-1,1], |2x-lambda(1-x^2)| <= 2+|lambda| < 9/4 < 3.
    # A and B also stay strictly within the same vertical bounds.
    if 2.0 + abs(lam) >= 3.0:
        errors.append("the projected arcs must remain inside the fixed rectangle")
    return errors


def require_valid_parameter(lam: float) -> None:
    errors = validate_family_parameter(lam)
    if errors:
        raise ValueError("; ".join(errors))
