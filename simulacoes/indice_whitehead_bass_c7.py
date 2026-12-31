#!/usr/bin/env python3
"""Exact index calculation for two Bass classes in Wh(C7).

Theoretical input: the Milnor square for Z[C7], K2(F7)=0,
SK1(Z[zeta_7])=0, and the established fundamental unit basis
E^+=<-1, alpha, beta>. This script checks the finite residue arithmetic
and the integral lattice determinants; it does not prove those theorems.
"""
from math import gcd

def det2(m):
    return m[0][0]*m[1][1]-m[0][1]*m[1][0]

def main():
    residues = {pow(2, k, 7) for k in range(3)}
    assert residues == {1, 2, 4}
    assert residues.intersection({1, 6}) == {1}
    assert pow(2, 3, 7) == 1 and pow(2, 1, 7) != 1

    # E0 = {(a,b) in Z^2 : a+b = 0 mod 3}.
    # Basis columns (1,-1) and (0,3) in E+ coordinates.
    E0_basis = ((1, 0), (-1, 3))
    assert abs(det2(E0_basis)) == 3

    # Bass columns in E+ coordinates: (-3,-3), (0,-6).
    bass_Eplus = ((-3, 0), (-3, -6))
    assert abs(det2(bass_Eplus)) == 18

    # Express Bass columns in E0 basis (eta1=alpha*beta^-1, eta2=beta^3).
    bass_E0 = ((-3, 0), (-2, -2))
    assert abs(det2(bass_E0)) == 6
    assert 18 // 3 == 6

    # Both Bass columns satisfy the residue condition.
    for a, b in [(-3, -3), (0, -6)]:
        assert (a+b) % 3 == 0

    print("F7 residue subgroup <2> = {1,2,4}: PASS")
    print("Intersection <2> with {+1,-1} = {1}: PASS")
    print("Index [E+ : E0] = 3: PASS")
    print("Bass determinant in E+ coordinates = 18: PASS")
    print("Bass determinant in E0 coordinates = 6: PASS")
    print("Exact index in Wh(C7), conditional on cited K-theory inputs: 6")

if __name__ == "__main__":
    main()
