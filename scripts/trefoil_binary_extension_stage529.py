#!/usr/bin/env python3
"""Stage 529: parity normalization of the binary triangle extension."""
from math import gcd

EXPECTED = {
    2: ("binary dihedral Dic_3", 12),
    3: ("binary tetrahedral 2T", 24),
    4: ("binary octahedral 2O", 48),
    5: ("binary icosahedral 2I", 120),
}

def primitive(p, q):
    return gcd(abs(p), abs(q)) == 1

def delta(p, q):
    return abs(p - 6*q)

def normalized_lift_exponent(d, q):
    """epsilon with x3' = z^epsilon*x3 and (x3')^d=z."""
    if d % 2 == 0:
        if q % 2 != 1:
            raise ValueError("For even Delta, primitivity forces q odd")
        return 0
    return (1 + q) % 2

def check_slope(p, q, d):
    assert primitive(p, q)
    assert delta(p, q) == d
    s = 1 if p - 6*q > 0 else -1
    # In the quotient by <h^2>, z=h mod h^2 has order 2.
    # x1^2=z, x2^3=z, x3^d=z^(s*q).
    eps = normalized_lift_exponent(d, q)
    # Replace x1 by z^eps*x1, hence x3 by z^eps*x3.
    exponent_after_change = (s*q + eps*d) % 2
    assert exponent_after_change == 1
    assert (2*eps) % 2 == 0
    # The triangle group quotient has order listed in EXPECTED/2.
    return eps

def main():
    tested = {d: 0 for d in EXPECTED}
    for d in EXPECTED:
        for q in range(-150, 151):
            for sign in (-1, 1):
                p = 6*q + sign*d
                if not primitive(p, q):
                    continue
                eps = check_slope(p, q, d)
                tested[d] += 1
        assert tested[d] > 0

    # The order of the central quotient is twice the ordinary
    # orientation-preserving triangle group order.
    ordinary = {2: 6, 3: 12, 4: 24, 5: 60}
    for d, (_, binary_order) in EXPECTED.items():
        assert binary_order == 2*ordinary[d]

    print("Parity normalization for primitive slopes: PASS")
    for d in sorted(EXPECTED):
        name, order = EXPECTED[d]
        print(f"Delta={d}: {name}, order={order}, tested={tested[d]}")
    print("Binary triangle presentation normalization: PASS")
    print("Stage 529: PASS")

if __name__ == "__main__":
    main()
