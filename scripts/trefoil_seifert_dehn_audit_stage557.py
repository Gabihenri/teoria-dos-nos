#!/usr/bin/env python3
"""Stage 557: audit conversion between project and Moser surgery conventions."""
from fractions import Fraction
from math import gcd

R, S = 3, 2  # Moser's convention requires r > s; trefoil K(3,2).
RS = R * S

def primitive(P, Q):
    return (P, Q) != (0, 0) and gcd(abs(P), abs(Q)) == 1

def to_moser(P, Q):
    # Project slope P*mu + Q*lambda = p_M*L - q_M*M.
    return Q, -P

def project_delta(P, Q):
    return abs(P - RS * Q)

def moser_sigma(P, Q):
    p_M, q_M = to_moser(P, Q)
    return abs(RS * p_M + q_M)

def fiber_intersection(P, Q):
    return abs(P * 1 - Q * RS)

def abs_euler(P, Q):
    d = project_delta(P, Q)
    if d == 0:
        raise ValueError("Fiber-parallel filling is the separate reducible case")
    if P == 0:
        return Fraction(0, 1)
    return Fraction(abs(P), RS * d)

def main():
    assert RS == 6
    examples = {
        (1, 0): (0, -1, 1, Fraction(1, 6)),  # meridian; Moser p_M != 0 excludes it
        (0, 1): (1, 0, 6, Fraction(0, 1)),   # longitude; Euclidean base
        (5, 1): (1, -5, 1, Fraction(5, 6)),
        (5, 2): (2, -5, 7, Fraction(5, 42)),
        (6, 1): (1, -6, 0, None),             # fiber slope; Moser sigma = 0
        (12, 1): (1, -12, 6, Fraction(1, 3)),
    }
    for (P, Q), (pm, qm, delta, e) in examples.items():
        assert primitive(P, Q)
        assert to_moser(P, Q) == (pm, qm)
        assert project_delta(P, Q) == delta
        assert moser_sigma(P, Q) == delta
        assert fiber_intersection(P, Q) == delta
        if delta > 0:
            assert abs_euler(P, Q) == e

    assert fiber_intersection(1, 0) == 1
    for P in range(-30, 31):
        for Q in range(-8, 9):
            if primitive(P, Q) and project_delta(P, Q) == 0:
                assert (P, Q) in {(6, 1), (-6, -1)}

    assert to_moser(1, 0)[0] == 0
    assert to_moser(0, 1)[0] == 1

    assert Fraction(1, 1) - Fraction(1, 6) == Fraction(5, 6)
    assert Fraction(1, 6) - Fraction(1, 6) == 0
    assert Fraction(1, 7) - Fraction(1, 6) < 0
    assert abs_euler(0, 1) == 0

    print("Moser/project slope conversion: PASS")
    print("Delta = |P - 6Q| and Moser sigma agree: PASS")
    print("Meridian-fiber intersection is one: PASS")
    print("Fiber-parallel primitive slope is unique up to sign: PASS")
    print("Finite and zero rational Euler cases separated: PASS")
    print("Stage 557: PASS")

if __name__ == "__main__":
    main()
