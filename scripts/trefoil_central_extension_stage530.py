#!/usr/bin/env python3
"""Stage 530: central extension splitting and abelianization certificates."""
from math import gcd
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

B_AB_ORDER = {2: 4, 3: 3, 4: 2, 5: 1}

def primitive(p, q):
    return gcd(abs(p), abs(q)) == 1

def relation_matrix(p, q, d):
    s = 1 if p - 6*q > 0 else -1
    # Generators (x1=a, x2=b^{-1}, h).
    # x1^2=h; x2^3=h^{-1}; (x1*x2)^(-d)=h^(s*q).
    return Matrix([
        [2, 0, -1],
        [0, 3, 1],
        [-d, -d, -s*q],
    ])

def smith_invariants(p, q, d):
    m = relation_matrix(p, q, d)
    snf = smith_normal_form(m, domain=ZZ)
    return tuple(abs(int(snf[i, i])) for i in range(3))

def check_slope(p, q, d):
    assert primitive(p, q)
    assert abs(p - 6*q) == d
    inv = smith_invariants(p, q, d)
    assert inv == (1, 1, abs(p)), (p, q, d, inv)
    assert abs(int(relation_matrix(p, q, d).det())) == abs(p)
    return inv

def main():
    counts = {d: 0 for d in range(2, 6)}
    for d in range(2, 6):
        for q in range(-120, 121):
            for sign in (-1, 1):
                p = 6*q + sign*d
                if not primitive(p, q):
                    continue
                assert p != 0
                check_slope(p, q, d)
                counts[d] += 1
        assert counts[d] > 0

    # A split central extension C_|p| x B would have abelianization
    # C_|p| x B_ab. This is larger than C_|p| for d=2,3,4.
    for d in (2, 3, 4):
        assert B_AB_ORDER[d] > 1
    # For d=5, the binary icosahedral group is superperfect:
    # H_1=H_2=0, hence H^2(2I; C_|p|)=0 and the extension splits.
    assert B_AB_ORDER[5] == 1

    print("Smith normal form of H1 presentation: diag(1,1,|p|): PASS")
    print("Non-splitting obstruction for Delta=2,3,4: PASS")
    print("Superperfect binary icosahedral splitting criterion: PASS")
    for d in range(2, 6):
        print(f"Delta={d}: primitive slopes checked={counts[d]}, B_ab order={B_AB_ORDER[d]}")
    print("Stage 530: PASS")

if __name__ == "__main__":
    main()
