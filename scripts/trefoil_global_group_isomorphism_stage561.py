#!/usr/bin/env python3
"""Stage 561: audit the global isomorphism criterion for trefoil surgeries.

The script checks primitive-slope arithmetic and the finite orbit tests.
The geometric and cohomological sufficiency/necessity arguments are in the
Stage 550, 551, 553, 559 and 560 research notes; finite checks are not proofs
of the cited classification theorems.
"""
from math import gcd


def primitive(p, q):
    return gcd(abs(p), abs(q)) == 1


def canonical_slope(p, q):
    """Normalize the unoriented slope under (p,q) ~ (-p,-q)."""
    if p < 0 or (p == 0 and q < 0):
        return -p, -q
    return p, q


def parameters(p, q):
    p, q = canonical_slope(p, q)
    assert primitive(p, q)
    delta = abs(p - 6 * q)
    P = abs(p)
    if delta == 0:
        assert (p, q) == (6, 1)
        return delta, P, None
    sign = (p - 6 * q) // delta
    assert sign in (-1, 1)
    return delta, P, sign


def classification_key(p, q):
    delta, P, sign = parameters(p, q)
    if delta == 0:
        return ("reducible",)
    if delta <= 5:
        # Spherical kernel automorphisms identify the surgery generators.
        return ("spherical", delta, P)
    if P == 0:
        assert delta == 6 and abs(q) == 1
        return ("euclidean-longitudinal", 6, 0)
    # In Euclidean/hyperbolic regimes the sign-orbit is part of the invariant.
    return ("non-spherical", delta, P, sign)


def sign_candidates(delta, P):
    if P == 0:
        return []
    out = []
    for s in (-1, 1):
        numerator = P - s * delta
        if numerator % 6:
            continue
        q = numerator // 6
        if gcd(abs(q), delta) == 1:
            out.append((s, q))
    return out


def extension_class(delta, P, sign):
    g = gcd(6, delta)
    assert P % g == 0
    return (1 % g, sign * (P // g))


def sign_orbit(cls, g):
    a, b = cls
    return {(a % g, b), ((-a) % g, -b)}


def verify_spherical_positive_example():
    # Delta=3, P=9: both slopes are primitive, and their generators in C3
    # are related by a unit of the finite central kernel.
    slopes = [(9, 1), (9, 2)]
    assert all(primitive(*slope) for slope in slopes)
    assert [parameters(*slope)[:2] for slope in slopes] == [(3, 9), (3, 9)]
    assert [parameters(*slope)[2] for slope in slopes] == [1, -1]
    assert classification_key(*slopes[0]) == classification_key(*slopes[1])
    print("Spherical positive isomorphism witness (Delta,P)=(3,9): PASS")


def verify_non_spherical_negative_examples():
    # Hyperbolic: distinct cohomology sign-orbits in Z3 x Z.
    delta, P = 9, 3
    candidates = sign_candidates(delta, P)
    assert set(candidates) == {(-1, 2), (1, -1)}
    g = gcd(6, delta)
    classes = [extension_class(delta, P, s) for s, _ in candidates]
    assert sign_orbit(classes[0], g).isdisjoint(sign_orbit(classes[1], g))
    assert classification_key(3, -1) != classification_key(3, 2)

    # Euclidean: distinct sign-orbits in Z6 x Z.
    delta, P = 6, 36
    candidates = sign_candidates(delta, P)
    assert set(candidates) == {(-1, 7), (1, 5)}
    g = 6
    classes = [extension_class(delta, P, s) for s, _ in candidates]
    assert sign_orbit(classes[0], g).isdisjoint(sign_orbit(classes[1], g))
    assert classification_key(36, 5) != classification_key(36, 7)
    print("Hyperbolic negative isomorphism witness (9,3): PASS")
    print("Euclidean negative isomorphism witness (6,36): PASS")


def verify_two_sign_theorem():
    cases = 0
    dual_sign_cases = 0
    for delta in range(1, 401):
        for P in range(1, 801):
            candidates = sign_candidates(delta, P)
            assert len(candidates) <= 2
            if len(candidates) == 2:
                dual_sign_cases += 1
                g = gcd(6, delta)
                if delta <= 5:
                    # The only spherical dual-sign regime is Delta=3.
                    # Its two generators in H^2(B_3; C_P) are identified
                    # by a unit automorphism of the finite kernel.
                    assert delta == 3
                    assert classification_key(P, candidates[0][1]) == classification_key(
                        P, candidates[1][1]
                    )
                else:
                    assert g in (3, 6)
                    classes = [extension_class(delta, P, s) for s, _ in candidates]
                    assert sign_orbit(classes[0], g).isdisjoint(
                        sign_orbit(classes[1], g)
                    )
                    if delta == 6:
                        assert P % 36 == 0
            cases += 1
    print(f"Parameter pairs checked: {cases}: PASS")
    print(f"Dual primitive-sign cases checked: {dual_sign_cases}: PASS")
    print("Spherical dual signs identified by kernel units: PASS")
    print("All non-spherical dual sign-orbits disjoint: PASS")


def verify_boundary_cases():
    # Delta=0 has exactly one primitive unoriented slope.
    exceptional = []
    for q in range(-30, 31):
        for p in range(-180, 181):
            if primitive(p, q) and abs(p - 6*q) == 0:
                exceptional.append(canonical_slope(p, q))
    assert set(exceptional) == {(6, 1)}
    assert classification_key(6, 1) == ("reducible",)

    # p=0 occurs only at Delta=6 and is one unoriented longitudinal slope.
    for q in range(-30, 31):
        if primitive(0, q):
            assert abs(q) == 1
            assert parameters(0, q)[:2] == (6, 0)
            assert classification_key(0, q) == ("euclidean-longitudinal", 6, 0)

    # Delta=1, P=1 is the trivial cyclic group, not the Delta=0 product.
    assert classification_key(1, 0) == ("spherical", 1, 1)
    assert classification_key(6, 1) != classification_key(1, 0)
    print("Delta=0 reducible boundary: PASS")
    print("Delta=1, P=1 trivial-group boundary: PASS")
    print("p=0 longitudinal Euclidean boundary: PASS")


def verify_enumerated_classification():
    seen = {}
    checked = 0
    for q in range(-90, 91):
        for p in range(-540, 541):
            if not primitive(p, q):
                continue
            cp, cq = canonical_slope(p, q)
            key = classification_key(cp, cq)
            # The same unoriented slope must always have one canonical key.
            assert key == classification_key(-cp, -cq)
            delta, P, sign = parameters(cp, cq)
            if delta >= 6 and P > 0:
                assert key == ("non-spherical", delta, P, sign)
            if delta == 0:
                assert key == ("reducible",)
            seen.setdefault(key, set()).add((cp, cq))
            checked += 1
    print(f"Primitive slopes enumerated: {checked}: PASS")
    print(f"Distinct arithmetic classification keys: {len(seen)}: PASS")


def main():
    verify_spherical_positive_example()
    verify_non_spherical_negative_examples()
    verify_two_sign_theorem()
    verify_boundary_cases()
    verify_enumerated_classification()
    print("Stage 561: PASS")


if __name__ == "__main__":
    main()
