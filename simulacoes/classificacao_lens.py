#!/usr/bin/env python3
"""Exact modular checks; this does not prove topological homeomorphism."""
from math import gcd
import argparse

def orbits(p: int, q: int):
    if p < 2 or gcd(p, q) != 1:
        raise ValueError("Require p >= 2 and gcd(p,q)=1")
    q %= p
    inv = pow(q, -1, p)
    return tuple(sorted({q, inv})), tuple(sorted({q, -q % p, inv, -inv % p}))

def compare(p: int, q: int, q2: int):
    oriented, unoriented = orbits(p, q)
    _, other = orbits(p, q2)
    return {"p": p, "q": q % p, "q2": q2 % p,
            "oriented": q2 % p in oriented,
            "unoriented": q2 % p in unoriented,
            "orbit_q": unoriented, "orbit_q2": other}

def surgery_parameter(P: int, Q: int):
    if gcd(P, Q) != 1 or abs(P - 6*Q) != 1:
        raise ValueError("Require primitive slope and |P-6Q|=1")
    p = abs(P)
    if p < 2:
        raise ValueError("p=1 is S^3; handle separately")
    q = 9*Q % p
    if gcd(p, q) != 1:
        raise AssertionError("Expected q to be a unit modulo p")
    return p, q

def self_test():
    assert orbits(7, 1)[1] == (1, 6)
    assert orbits(7, 2)[1] == (2, 3, 4, 5)
    assert not compare(7, 1, 2)["unoriented"]
    assert surgery_parameter(5, 1) == (5, 4)
    assert surgery_parameter(7, 1) == (7, 2)
    print("OK: modular lens classification checks")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--p", type=int)
    parser.add_argument("--q", type=int)
    parser.add_argument("--q2", type=int)
    parser.add_argument("--surgery", nargs=2, type=int, metavar=("P", "Q"))
    a = parser.parse_args()
    if a.self_test:
        self_test()
    elif a.surgery:
        print("Lens parameters:", surgery_parameter(*a.surgery))
    elif None not in (a.p, a.q, a.q2):
        print(compare(a.p, a.q, a.q2))
    else:
        parser.error("Use --self-test, --surgery P Q, or --p P --q Q --q2 Q2")
