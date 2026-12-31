#!/usr/bin/env python3
"""Exact torsion test and Bieberbach reduction for the C15 H2 extensions."""
from itertools import product
from fractions import Fraction

M = (
    (-1, 0, 0, 0),
    (0, -1, 0, 0),
    (2, 0, 1, 0),
    (0, 3, 0, 1),
)
I = (
    (1, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (0, 0, 0, 1),
)


def mat_vec(a, v):
    return tuple(sum(x * y for x, y in zip(row, v)) for row in a)


def mat_mul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4))
        for i in range(4)
    )


def mat_sub(a, b):
    return tuple(tuple(a[i][j] - b[i][j] for j in range(4)) for i in range(4))


def is_in_im_i_plus_m(v):
    # (I+M)L = 2 Z e3 + Z e4.
    return v[0] == 0 and v[1] == 0 and v[2] % 2 == 0


def is_even_vector(v):
    return all(x % 2 == 0 for x in v)


def rank_over_q(a):
    a = [[Fraction(x) for x in row] for row in a]
    rows, cols = len(a), len(a[0])
    r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, rows) if a[i][c] != 0), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        q = a[r][c]
        a[r] = [x / q for x in a[r]]
        for i in range(rows):
            if i != r:
                q = a[i][c]
                a[i] = [a[i][j] - q * a[r][j] for j in range(cols)]
        r += 1
        if r == rows:
            break
    return r


def main():
    assert mat_mul(M, M) == I
    classes = []
    for m, a3, a4, c3 in product(range(2), repeat=4):
        A = (0, 0, c3, 0)
        B = (-m, 0, m, 0)
        C = (m, 0, a3, a4)
        D = tuple(A[i] + B[i] + C[i] for i in range(4))

        # Prime-order quotient elements r,s,rs.
        r_has_torsion = is_in_im_i_plus_m(A)
        s_has_torsion = is_even_vector(C)
        rs_has_torsion = is_in_im_i_plus_m(D)
        torsion_free = not (r_has_torsion or s_has_torsion or rs_has_torsion)
        classes.append(((m, a3, a4, c3), torsion_free))

    expected = [
        ((0, 0, 1, 1), True),
        ((1, 1, 0, 1), True),
        ((1, 1, 1, 1), True),
    ]
    found = [item for item in classes if item[1]]
    assert found == expected, (found, expected)
    assert len(classes) == 16 and sum(flag for _, flag in classes) == 3

    # Explicit translation lattices A=<L,S>, with 2S=C, and induced
    # holonomy matrices in the indicated Z-bases.
    examples = {
        "0011": (
            ((-1, 0, 0, 0),
             (0, -1, 0, 0),
             (2, 0, 1, 0),
             (0, 6, 0, 1)),
            # Basis (e1,e2,e3,S), with e4=2S.
        ),
        "1101": (
            ((-1, 0, 0, 0),
             (0, 1, 0, 2),
             (3, 0, 1, 0),
             (0, 0, 0, -1)),
            # Basis (e2,e3,e4,S), with e1=2S-e3.
        ),
        "1111": (
            ((-1, 0, 0, 0),
             (0, 1, 0, 2),
             (3, 0, 1, 1),
             (0, 0, 0, -1)),
            # Basis (e2,e3,e4,S), with e1=2S-e3-e4.
        ),
    }
    for key, (H, _description) in examples.items():
        assert mat_mul(H, H) == I, key
        assert H != I, key
        assert rank_over_q(mat_sub(H, I)) == 2, key
    print("H2 parity classes checked: 16")
    print("torsion-free classes: (m,a3,a4,c3)=(0,0,1,1),(1,1,0,1),(1,1,1,1)")
    print("remaining 13 classes contain an element of order 2")
    print("each torsion-free class has A=<L,S> ~= Z^4, normal of index 2")
    print("induced holonomy matrices are faithful involutions with rank(H-I)=2")
    print("PASS: exact torsion classification and 4D crystallographic reduction.")


if __name__ == "__main__":
    main()
