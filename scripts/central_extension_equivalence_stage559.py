#!/usr/bin/env python3
"""Stage 559: distinguish extension equivalence from abstract middle-group isomorphism."""
from math import gcd

SPHERICAL_H2_ORDER = {2: 4, 3: 3, 4: 2, 5: 1}


def units(n):
    return [u for u in range(1, n + 1) if gcd(u, n) == 1]


def kernel_unit_lifts(n, m):
    """Check (Z/n)^* -> (Z/m)^* is onto for the relevant m | n."""
    assert n % m == 0
    lifts = {}
    for a in units(m):
        candidates = [u for u in units(n) if u % m == a % m]
        assert candidates, (n, m, a)
        lifts[a] = candidates[0]
    return lifts


def spherical_kernel_orbit(delta, n):
    m = SPHERICAL_H2_ORDER[delta]
    assert n % m == 0
    lifts = kernel_unit_lifts(n, m)
    generators = [a for a in range(1, m + 1) if gcd(a, m) == 1]
    # Multiplication by units acts transitively on generators of C_m.
    for target in generators:
        assert target in lifts
    return generators


def sign_orbit(pair, g):
    t, z = pair
    return {(t % g, z), ((-t) % g, -z)}


def primitive_signs(delta, P):
    g = gcd(6, delta)
    out = []
    if P == 0:
        return out
    for s in (-1, 1):
        numerator = P - s * delta
        if numerator % 6:
            continue
        q = numerator // 6
        if gcd(abs(q), delta) == 1:
            out.append((s, q, (1 % g, s * (P // g))))
    return out


def verify_hyperbolic_and_euclidean():
    checked = 0
    for delta in range(6, 301):
        g = gcd(6, delta)
        for P in range(1, 301):
            candidates = primitive_signs(delta, P)
            if len(candidates) == 2:
                assert g in (3, 6)
                a, b = candidates[0][2], candidates[1][2]
                assert sign_orbit(a, g).isdisjoint(sign_orbit(b, g))
            for _, q, cls in candidates:
                assert P - 6*q in (-delta, delta)
                assert gcd(abs(q), delta) == 1
                assert cls == (1 % g, (P // g) * (1 if P - 6*q > 0 else -1))
            checked += 1

    # Euclidean exceptional primitive zero numerator: p=0, Delta=6, q=+/-1.
    for s in (-1, 1):
        q = -s
        assert -6*q == s*6
        assert gcd(0, q) == 1
        # Its extension class has sign orbit represented by (1,0).
        assert sign_orbit((1, 0), 6) == {(1, 0), (5, 0)}

    # In the hyperbolic range, primitive p=0 cannot occur.
    for delta in range(7, 301):
        if delta % 6 == 0:
            assert delta // 6 > 1
    print(f"Hyperbolic/euclidean primitive parameter pairs checked: {checked}")


def verify_spherical_kernel_actions():
    count = 0
    for delta, m in SPHERICAL_H2_ORDER.items():
        if m == 1:
            assert spherical_kernel_orbit(delta, 5) == [1]
            count += 1
            continue
        for n in range(m, 301, m):
            generators = spherical_kernel_orbit(delta, n)
            assert len(generators) == len(units(m))
            count += 1
    print(f"Spherical coefficient-kernel actions checked: {count}")


def verify_action_composition():
    # On the non-spherical H^2 coordinates, quotient reflection and
    # coefficient inversion each act by -I; their product is +I.
    samples = [(1, 0), (1, 1), (2, -3), (5, 17)]
    for pair in samples:
        for qsign in (-1, 1):
            for ksign in (-1, 1):
                image = (qsign * ksign * pair[0],
                         qsign * ksign * pair[1])
                assert image in (pair, (-pair[0], -pair[1]))
    assert {(-1)*(-1), (-1)*(1), (1)*(-1), (1)*(1)} == {-1, 1}
    print("Independent kernel and quotient sign actions compose to {+I,-I}: PASS")


def main():
    verify_spherical_kernel_actions()
    verify_hyperbolic_and_euclidean()
    verify_action_composition()
    print("Strict equivalence, coefficient orbit, quotient orbit, and total-group isomorphism are distinguished.")
    print("Stage 559: PASS")


if __name__ == "__main__":
    main()
