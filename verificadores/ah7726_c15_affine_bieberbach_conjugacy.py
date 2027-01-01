#!/usr/bin/env python3
"""AH.7.726-C15: explicit affine conjugacy and Bieberbach group isomorphism M2 -> M3."""
from fractions import Fraction as Q

H2 = (
    (-1, 0, 0, 0),
    (0, 1, 0, 2),
    (3, 0, 1, 0),
    (0, 0, 0, -1),
)
H3 = (
    (-1, 0, 0, 0),
    (0, 1, 0, 2),
    (3, 0, 1, 1),
    (0, 0, 0, -1),
)
a2 = (0, 1, 0, 0)
a3 = (0, 1, 0, 0)
P = (
    (1, 0, 0, 1),
    (-3, 1, -2, 0),
    (-3, 0, -1, -2),
    (0, 0, 0, 1),
)

def mm(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(4))
                       for j in range(4)) for i in range(4))

def mv(A, v):
    return tuple(sum(A[i][j] * v[j] for j in range(4)) for i in range(4))

def det(A):
    M = [[Q(x) for x in row] for row in A]
    out = Q(1)
    for c in range(4):
        pivot = next((r for r in range(c, 4) if M[r][c]), None)
        if pivot is None:
            return Q(0)
        if pivot != c:
            M[c], M[pivot] = M[pivot], M[c]
            out = -out
        p = M[c][c]
        out *= p
        for r in range(c + 1, 4):
            f = M[r][c] / p
            for j in range(c + 1, 4):
                M[r][j] -= f * M[c][j]
    return out

def inverse_unimodular(A):
    M = [[Q(A[i][j]) for j in range(4)] +
         [Q(int(i == j)) for j in range(4)] for i in range(4)]
    for c in range(4):
        pivot = next(r for r in range(c, 4) if M[r][c])
        M[c], M[pivot] = M[pivot], M[c]
        p = M[c][c]
        M[c] = [x / p for x in M[c]]
        for r in range(4):
            if r != c:
                f = M[r][c]
                M[r] = [M[r][j] - f * M[c][j] for j in range(8)]
    return tuple(tuple(int(M[i][j + 4]) for j in range(4)) for i in range(4))

def main():
    I = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    Pinv = inverse_unimodular(P)
    assert det(P) == -1
    assert mm(P, Pinv) == I and mm(Pinv, P) == I
    assert mm(H2, H2) == I and mm(H3, H3) == I
    assert mv(H2, a2) == a2 and mv(H3, a3) == a3
    assert mm(P, H2) == mm(H3, P), "linear holonomy conjugacy failed"
    assert mv(P, a2) == a3, "affine half-translation not transported"
    assert mv(P, tuple(2*x for x in a2)) == tuple(2*x for x in a3)

    # The affine generators are g_i(x)=H_i x+a_i/2. Verify P g_2 = g_3 P.
    # Since P is in GL(4,Z), it also maps the full translation lattice bijectively.
    assert all(isinstance(x, int) for row in P + Pinv for x in row)
    print("det(P) =", det(P), "; P and P^-1 are integral.")
    print("P H2 = H3 P: PASS.")
    print("P a2 = a3: PASS.")
    print("P maps Z^4 bijectively to Z^4: PASS.")
    print("Affine identity P o g2 = g3 o P: PASS.")
    print("Group map: t_z -> t_(Pz), g2 -> g3.")
    print("Relations checked: lattice conjugation, g2^2=t_a2, and their transported counterparts.")
    print("CONCLUSION: the affine crystallographic groups Gamma_2 and Gamma_3 are explicitly isomorphic.")
    print("The induced map R^4/Gamma_2 -> R^4/Gamma_3 is an affine homeomorphism.")
    print("Scope: the two explicit Bieberbach models M2 and M3 encoded here; no inference about M1 or other C15 spaces.")
    print("This does not compute Wh(C15) or Whitehead torsion of an unrelated map.")

if __name__ == "__main__":
    main()

# Re-trigger the exact arithmetic check after workflow registration.
