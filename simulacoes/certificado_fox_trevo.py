#!/usr/bin/env python3
"""Exact Fox derivative calculation for the trefoil group presentation."""
from __future__ import annotations
from collections import defaultdict

def clean(p: defaultdict[int, int]) -> dict[int, int]:
    return {k: v for k, v in p.items() if v}

def fox_abelianized(word: str, target: str) -> dict[int, int]:
    """Fox derivative followed by x,y -> t; uppercase means inverse."""
    result: defaultdict[int, int] = defaultdict(int)
    prefix = 0
    for letter in word:
        if letter == target:
            result[prefix] += 1
            prefix += 1
        elif letter == target.upper():
            result[prefix - 1] -= 1
            prefix -= 1
        elif letter in "xy":
            prefix += 1
        elif letter in "XY":
            prefix -= 1
        else:
            raise ValueError(f"invalid letter: {letter}")
    return clean(result)

def main() -> None:
    # r = x y x y^-1 x^-1 y^-1
    relator = "xyxYXY"
    dx = fox_abelianized(relator, "x")
    dy = fox_abelianized(relator, "y")
    expected = {0: 1, 1: -1, 2: 1}
    assert dx == expected
    assert dy == {k: -v for k, v in expected.items()}
    assert all(dx.get(k, 0) + dy.get(k, 0) == 0 for k in set(dx) | set(dy))
    print(f"relator={relator}")
    print(f"fox_dx={dict(sorted(dx.items()))}")
    print(f"fox_dy={dict(sorted(dy.items()))}")
    print("alexander_polynomial=1-t+t^2 (up to Laurent units)")
    print("symmetric_normalization=t^-1-t^0+t")
    print("span=2")
    print("scope=exact Fox derivative for the stated presentation")

if __name__ == "__main__":
    main()
