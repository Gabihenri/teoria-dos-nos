#!/usr/bin/env python3
"""AH.7.570-C15: explicit integral normalization of the free intersection form."""
MODELS = ("M1", "M2", "M3")


def gram(m):
    # AH.505 basis (zbar,w): zbar^2=0, zbar.w=1, w^2=m.
    return ((0, 1), (1, m))


def change_to_hyperbolic(m):
    # Spin/Wu gives m=2k. Replace w by w-k*zbar.
    assert m % 2 == 0
    k = m // 2
    Q = gram(m)
    # P has columns zbar and w-k*zbar.
    P = ((1, -k), (0, 1))
    # Compute P^T Q P over Z without a numerical choice of m.
    q11 = Q[0][0]
    q12 = Q[0][1] - k * Q[0][0]
    q22 = m - 2*k
    Qnew = ((q11, q12), (q12, q22))
    assert P[0][0]*P[1][1] - P[0][1]*P[1][0] == 1
    assert Qnew == ((0, 1), (1, 0))
    return k, P, Qnew


def main():
    for name in MODELS:
        # Wu formula: for an oriented spin 4-manifold, v2=w2=0.
        # Therefore <x^2,[M]>=<v2*x,[M]>=0 for every x in H2.
        # In particular, m=w^2 is even.
        sample_even_values = (-8, -4, 0, 2, 6, 10)
        for m in sample_even_values:
            k, P, Qnew = change_to_hyperbolic(m)
            assert Qnew == ((0,1),(1,0))
            assert Qnew[0][0] == Qnew[1][1] == 0
            assert Qnew[0][1] == Qnew[1][0] == 1
        # The symbolic reduction is m=2k -> m-2k=0 for arbitrary k.
        print(name, ": m is even by spin/Wu; basis change w' = w-(m/2)zbar.")
        print(name, ": free intersection form is the hyperbolic plane U.")
        print(name, ": det(U)=-1, signature (1,1), even and unimodular.")

    print("PASS: the rank-two free intersection form is integrally isometric to U for all models.")
    print("This does not determine torsion linking pairings or the full integral cohomology ring.")
    print("No conclusion about Wh(C15) is drawn.")


if __name__ == "__main__":
    main()
