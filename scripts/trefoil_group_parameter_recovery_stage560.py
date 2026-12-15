#!/usr/bin/env python3
"""Stage 560: recover surgery parameters from abstract group invariants.

Finite enumeration checks the arithmetic parameterization. The proof that
these signatures are abstract-group invariants is recorded in the diary and
depends on the characteristic-center and extension results of Stages 533-559.
"""
from math import gcd

SPHERICAL_QUOTIENT_ORDER = {1: 1, 2: 6, 3: 12, 4: 24, 5: 60}


def primitive(p, q):
    return gcd(abs(p), abs(q)) == 1


def delta_of(p, q):
    return abs(p - 6 * q)


def quotient_signature(delta):
    if 1 <= delta <= 5:
        return ("finite", SPHERICAL_QUOTIENT_ORDER[delta])
    if delta == 6:
        return ("euclidean-virtually-Z2",)
    if delta >= 7:
        return ("hyperbolic-triangle-max-torsion", delta)
    raise ValueError("delta=0 is a separate reducible filling")


def recover_delta(signature):
    for d, order in SPHERICAL_QUOTIENT_ORDER.items():
        if signature == ("finite", order):
            return d
    if signature == ("euclidean-virtually-Z2",):
        return 6
    if (len(signature) == 2
            and signature[0] == "hyperbolic-triangle-max-torsion"):
        return signature[1]
    raise ValueError(f"unknown quotient signature: {signature}")


def total_group_signature(p, q):
    assert primitive(p, q)
    delta = delta_of(p, q)
    P = abs(p)
    if delta == 0:
        # Stage 553: C2 * C3, with trivial center and abelianization C6.
        return {
            "delta": 0,
            "center": ("trivial",),
            "quotient": ("not-a-central-Seifert-extension",),
            "abelianization": ("C6",),
            "total_type": ("infinite-nonabelian-free-product",),
        }

    # Stage 543: for delta >= 1, center is exactly the regular fiber.
    if delta == 1:
        center = ("cyclic-order", P)
        quotient = quotient_signature(delta)
        abelianization = ("cyclic-order", P)
    elif 2 <= delta <= 5:
        center = ("cyclic-order", 2 * P)
        quotient = quotient_signature(delta)
        abelianization = ("cyclic-order", P)
    else:
        center = ("infinite-cyclic",)
        quotient = quotient_signature(delta)
        abelianization = ("infinite-cyclic",) if P == 0 else ("cyclic-order", P)

    return {
        "delta": delta,
        "center": center,
        "quotient": quotient,
        "abelianization": abelianization,
        "total_type": ("Seifert-filling-family",),
    }


def recover_parameters(signature):
    delta = signature["delta"]
    if delta == 0:
        assert signature["center"] == ("trivial",)
        assert signature["abelianization"] == ("C6",)
        return (0, 6)  # P=6 is the primitive exceptional slope (6,1), up to sign.
    recovered_delta = recover_delta(signature["quotient"])
    assert recovered_delta == delta

    if delta == 1:
        P = signature["center"][1]
        assert signature["center"] == ("cyclic-order", P)
    elif 2 <= delta <= 5:
        center_order = signature["center"][1]
        assert center_order % 2 == 0
        P = center_order // 2
    else:
        h1 = signature["abelianization"]
        if h1 == ("infinite-cyclic",):
            P = 0
            assert delta == 6
        else:
            assert h1[0] == "cyclic-order"
            P = h1[1]
    return recovered_delta, P


def primitive_signs(delta, P):
    if P == 0:
        return []
    out = []
    for s in (-1, 1):
        numerator = P - s * delta
        if numerator % 6:
            continue
        q = numerator // 6
        if gcd(q, delta) == 1:
            out.append((s, q))
    return out


def verify_parameter_recovery():
    checked = 0
    signatures = set()
    for q in range(-120, 121):
        for p in range(-720, 721):
            if not primitive(p, q):
                continue
            delta = delta_of(p, q)
            sig = total_group_signature(p, q)
            if delta == 0:
                assert (abs(p), abs(q)) == (6, 1)
                assert sig["center"] == ("trivial",)
            else:
                recovered = recover_parameters(sig)
                assert recovered == (delta, abs(p)), (p, q, sig, recovered)
            checked += 1
            signatures.add((delta, abs(p), sig["center"],
                            sig["quotient"], sig["abelianization"]))
    print(f"Primitive slopes audited: {checked}")
    print("Delta and P recovered in every nonexceptional sampled case: PASS")
    print("Delta=0 detected as the separate C2*C3 branch: PASS")


def verify_delta_separation():
    signatures = [quotient_signature(d) for d in range(1, 301)]
    assert len(set(signatures)) == len(signatures)
    assert recover_delta(quotient_signature(6)) == 6
    assert recover_delta(quotient_signature(7)) == 7
    print("Quotient signatures distinguish Delta=1..300: PASS")
    print("Spherical / Euclidean / hyperbolic transition: PASS")


def verify_same_delta_P_can_split():
    # Delta=9, P=3: both primitive signs exist, but Stage 547/550
    # gives distinct joint sign-orbits (1,1) and (1,-1) in C3 x Z.
    delta, P = 9, 3
    candidates = primitive_signs(delta, P)
    assert set(candidates) == {(-1, 2), (1, -1)}
    g = gcd(6, delta)
    classes = {(1 % g, s * P // g) for s, _ in candidates}
    orbits = [{(t % g, z), ((-t) % g, -z)} for t, z in classes]
    assert len(orbits) == 2 and orbits[0].isdisjoint(orbits[1])

    # Euclidean example: Delta=6, P=36, two primitive signs.
    candidates6 = primitive_signs(6, 36)
    assert set(candidates6) == {(-1, 7), (1, 5)}
    g6 = 6
    classes6 = {(1, s * 36 // g6) for s, _ in candidates6}
    orbits6 = [{(t % g6, z), ((-t) % g6, -z)} for t, z in classes6]
    assert len(orbits6) == 2 and orbits6[0].isdisjoint(orbits6[1])

    print("Same (Delta,P) can yield two distinct extension orbits: PASS")
    print("Hyperbolic witness (9,3): PASS")
    print("Euclidean witness (6,36): PASS")


def verify_zero_slope_boundary():
    exceptional = []
    for q in range(-20, 21):
        for p in range(-120, 121):
            if primitive(p, q) and delta_of(p, q) == 0:
                exceptional.append((p, q))
    assert set(exceptional) == {(-6, -1), (6, 1)}
    sig = total_group_signature(6, 1)
    assert sig["center"] == ("trivial",)
    assert sig["abelianization"] == ("C6",)
    assert sig["total_type"] == ("infinite-nonabelian-free-product",)
    print("Unique primitive Delta=0 slope up to simultaneous sign: PASS")
    print("Delta=0 separated by infinite nonabelian group and trivial center: PASS")


def main():
    verify_parameter_recovery()
    verify_delta_separation()
    verify_same_delta_P_can_split()
    verify_zero_slope_boundary()
    print("Stage 560: PASS")


if __name__ == "__main__":
    main()
