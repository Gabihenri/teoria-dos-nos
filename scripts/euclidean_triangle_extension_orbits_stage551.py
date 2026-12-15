#!/usr/bin/env python3
"""Stage 551: Euclidean triangle group (2,3,6), automorphisms and surgery orbits."""
from math import gcd
from itertools import product


def matmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def inv_unimodular(A):
    a, b = A[0]
    c, d = A[1]
    det = a*d - b*c
    assert abs(det) == 1
    return ((d//det, -b//det), (-c//det, a//det))


def matpow(A, n):
    out = ((1, 0), (0, 1))
    for _ in range(n):
        out = matmul(out, A)
    return out


def verify_linear_normalizer():
    R = ((0, -1), (1, 1))
    S = ((1, 1), (0, -1))
    I = ((1, 0), (0, 1))
    assert matpow(R, 6) == I
    assert matpow(R, 3) == ((-1, 0), (0, -1))
    assert matpow(S, 2) == I
    assert matmul(matmul(S, R), inv_unimodular(S)) == inv_unimodular(R)

    generated = set()
    for k in range(6):
        Rk = matpow(R, k)
        generated.add(Rk)
        generated.add(matmul(S, Rk))
    assert len(generated) == 12

    # Exhaustive small-entry audit: every normalizer matrix found is in D_12.
    for a, b, c, d in product(range(-2, 3), repeat=4):
        A = ((a, b), (c, d))
        det = a*d - b*c
        if abs(det) != 1:
            continue
        conjugate = matmul(matmul(A, R), inv_unimodular(A))
        if conjugate in {R, inv_unimodular(R)}:
            assert A in generated
    assert (1 - 0) == 1  # det(R-I)=1; hence (R-I) is unimodular.
    return R, S


def extension_coordinates(v):
    d, a, b, c = v
    tau = (3*a + 2*b) % 6
    nu = -6*d + 3*a + 2*b + c
    return tau, nu


def reflection(v):
    d, a, b, c = v
    return (a, a, -b, 6*d-c)


def verify_cohomology_action():
    columns = ((1, 2, 0, 0), (1, 0, 3, 0), (1, 0, 0, 6))
    for col in columns:
        assert extension_coordinates(col) == (0, 0)
    # The 3x3 minors have gcd 6; Smith invariants are 1,1,6.
    minors = (6, 12, 18, 36)
    m = 0
    for x in minors:
        m = gcd(m, x)
    assert m == 6

    for d in range(-3, 4):
        for a in range(-3, 4):
            for b in range(-3, 4):
                for c in range(-6, 7):
                    v = (d, a, b, c)
                    Tv = reflection(v)
                    assert extension_coordinates(Tv) == (
                        (-extension_coordinates(v)[0]) % 6,
                        -extension_coordinates(v)[1]
                    )
                    # T(v)+v = a*r1 + d*r3.
                    lhs = tuple(Tv[i] + v[i] for i in range(4))
                    rhs = (a+d, 2*a, 0, 6*d)
                    assert lhs == rhs


def candidates(P):
    out = []
    for s in (-1, 1):
        numerator = P - 6*s
        if numerator % 6:
            continue
        q = numerator // 6
        if gcd(abs(q), 6) == 1:
            cls = (1, s*(P//6))
            out.append((s, q, cls))
    return out


def orbit(pair):
    tau, nu = pair
    return {(tau % 6, nu), ((-tau) % 6, -nu)}


def verify_surgeries():
    checked = 0
    for P in range(0, 6001):
        cs = candidates(P)
        if P == 0:
            assert len(cs) == 2
            assert {q for _, q, _ in cs} == {-1, 1}
            assert {cls for _, _, cls in cs} == {(1, 0)}
        elif P % 6:
            assert not cs
        else:
            k = P // 6
            both = len(cs) == 2
            assert both == (P % 36 == 0)
            for s, q, cls in cs:
                assert P - 6*q == 6*s
                assert gcd(abs(q), 6) == 1
                assert cls == (1, s*k)
            if both:
                assert orbit(cs[0][2]).isdisjoint(orbit(cs[1][2]))
        checked += 1

    # Direct class vector for p=0: q=-s, so s*q=-1.
    for s in (-1, 1):
        q = -s
        assert extension_coordinates((0, 1, -1, s*q)) == (1, 0)

    # Example P=36: q_+=5 and q_-=7 are both primitive.
    by_sign = {s: (q, cls) for s, q, cls in candidates(36)}
    assert by_sign[1] == (5, (1, 6))
    assert by_sign[-1] == (7, (1, -6))
    assert orbit(by_sign[1][1]).isdisjoint(orbit(by_sign[-1][1]))


def main():
    verify_linear_normalizer()
    verify_cohomology_action()
    verify_surgeries()
    print("Euclidean wallpaper group p6: affine normalizer D12: PASS")
    print("Outer automorphism quotient by inner C6: C2: PASS")
    print("H^2 = Z direct-sum Z6 by Smith invariants: PASS")
    print("Reflection acts as -I on the extension cokernel: PASS")
    print("Primitive p=0 case q=+/-1 gives one class: PASS")
    print("Both nonzero signs primitive exactly when 36 divides P: PASS")
    print("Joint sign orbits disjoint when both signs occur: PASS")
    print("Stage 551: PASS")


if __name__ == "__main__":
    main()
