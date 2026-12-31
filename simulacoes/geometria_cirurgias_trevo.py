#!/usr/bin/env python3
"""Exact arithmetic checks for Seifert geometries of trefoil fillings."""
from fractions import Fraction
from math import gcd

def classify(p: int, q: int) -> dict[str, object]:
    if gcd(abs(p), abs(q)) != 1:
        raise ValueError("slope pair must be primitive")
    delta = abs(p - 6 * q)
    if delta == 0:
        return {"delta": 0, "chi": None, "e_abs": None, "geometry": "separate-fiber-slope"}
    chi = Fraction(1, delta) - Fraction(1, 6)
    e_abs = Fraction(abs(p), 6 * delta)
    if chi > 0:
        geometry = "S3"
    elif chi == 0 and e_abs == 0:
        geometry = "E3"
    elif chi == 0:
        geometry = "Nil"
    else:
        geometry = "SLtilde2R"
    return {"delta": delta, "chi": chi, "e_abs": e_abs, "geometry": geometry}

def main() -> None:
    cases = {(1, 0): "S3", (5, 1): "S3", (5, 2): "SLtilde2R",
             (0, 1): "E3", (12, 1): "Nil",
             (6, 1): "separate-fiber-slope"}
    for slope, expected in cases.items():
        result = classify(*slope)
        assert result["geometry"] == expected, (slope, result)
        print(f"slope={slope}, result={result}")
    for q in range(-5, 6):
        if abs(q) == 1:
            assert abs(0 - 6 * q) == 6
    print("primitive_p_zero_implies_delta_6: PASS")
    print("scope=exact arithmetic plus classical Seifert geometry classification")

if __name__ == "__main__":
    main()
