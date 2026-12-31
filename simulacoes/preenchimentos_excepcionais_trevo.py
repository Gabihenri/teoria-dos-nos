#!/usr/bin/env python3
"""Exact arithmetic checks for exceptional Dehn fillings on the trefoil."""
from math import gcd

def analyze(p: int, q: int) -> dict[str, object]:
    if gcd(abs(p), abs(q)) != 1:
        raise ValueError("slope must be primitive")
    delta = abs(p - 6 * q)
    if delta == 0:
        case = "fiber-parallel-connected-sum"
    elif delta == 1:
        case = "lens"
    else:
        case = "not-lens-by-Moser-criterion"
    h1 = f"Z/{abs(p)}Z" if p else "Z"
    lens_parameter = (p, 9 * q) if delta == 1 else None
    return {"slope": (p, q), "delta": delta, "case": case,
            "H1": h1, "lens_parameter": lens_parameter}

def main() -> None:
    cases = {
        (5, 1): ("lens", "Z/5Z", (5, 9)),
        (7, 1): ("lens", "Z/7Z", (7, 9)),
        (1, 0): ("lens", "Z/1Z", (1, 0)),
        (6, 1): ("fiber-parallel-connected-sum", "Z/6Z", None),
        (0, 1): ("not-lens-by-Moser-criterion", "Z", None),
    }
    for slope, expected in cases.items():
        result = analyze(*slope)
        assert (result["case"], result["H1"], result["lens_parameter"]) == expected
        print(result)
    assert analyze(6, 1)["delta"] == 0
    assert analyze(6, 1)["case"] != "lens"
    print("scope=exact slope and homology arithmetic; Moser theorem is cited")

if __name__ == "__main__":
    main()
