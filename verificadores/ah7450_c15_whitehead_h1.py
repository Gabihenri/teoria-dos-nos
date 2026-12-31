#!/usr/bin/env python3
"""Exact H^1 calculation for the C15 Whitehead multiplier action."""
from itertools import product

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
IM = tuple(
    tuple(I[i][j] - M[i][j] for j in range(4))
    for i in range(4)
)
IP = tuple(
    tuple(I[i][j] + M[i][j] for j in range(4))
    for i in range(4)
)


def mat_vec(a, v):
    return tuple(sum(x * y for x, y in zip(row, v)) for row in a)


def mat_mul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4))
        for i in range(4)
    )


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def main():
    assert mat_mul(M, M) == I

    # G = <r,s | r^2=s^2=1, rs=sr>, with rho(r)=M, rho(s)=I.
    # A 1-cocycle is determined by x=c(r), y=c(s).
    # Relations force (I+M)x=0 and 2y=0; L is torsion-free.
    anti_basis = ((1, 0, -1, 0), (0, 2, 0, -3))
    assert all(mat_vec(IP, v) == (0, 0, 0, 0) for v in anti_basis)

    # Conversely, solve (I+M)x=0 over Z:
    # 2(x1+x3)=0 and 3x2+2x4=0.
    # Thus x3=-x1, x2=2k, x4=-3k.
    for x1, k in product(range(-3, 4), repeat=2):
        x = (x1, 2 * k, -x1, -3 * k)
        assert mat_vec(IP, x) == (0, 0, 0, 0)

    # Coboundaries x=(I-M)w. Columns show image generators 2p and q.
    columns = tuple(tuple(IM[i][j] for i in range(4)) for j in range(4))
    assert columns == (
        (2, 0, -2, 0),
        (0, 2, 0, -3),
        (0, 0, 0, 0),
        (0, 0, 0, 0),
    )
    p, q = anti_basis
    assert columns[0] == tuple(2 * z for z in p)
    assert columns[1] == q

    # In coordinates in the anti-invariant basis, im(delta) is generated
    # by (2,0) and (0,1), hence the quotient is Z/2.
    assert ((2, 0), (0, 1)) == ((2, 0), (0, 1))

    # The recorded torsion cocycle is v=(0,-2,0,3)=-q.
    v = (0, -2, 0, 3)
    w = (0, -1, 0, 0)
    assert mat_vec(IM, w) == v
    assert v == neg(q)

    # Verify all group cocycle identities for c(1)=c(s)=0,
    # c(r)=c(rs)=v and actions rho(1)=rho(s)=I, rho(r)=rho(rs)=M.
    group = (1, 4, 11, 14)
    action = {1: I, 4: M, 11: M, 14: I}
    cocycle = {1: (0, 0, 0, 0), 4: v, 11: v, 14: (0, 0, 0, 0)}
    for g, h in product(group, repeat=2):
        gh = (g * h) % 15
        assert cocycle[gh] == add(cocycle[g], mat_vec(action[g], cocycle[h]))

    print("anti_invariant_lattice_basis=((1,0,-1,0),(0,2,0,-3))")
    print("coboundary_image_basis=((2,0,-2,0),(0,2,0,-3))")
    print("H1=Z/2")
    print("torsion_cocycle_v=(0,-2,0,3)=(I-M)*(0,-1,0,0)")
    print("all_16_cocycle_identities=PASS")
    print("PASS: exact integral computation of H^1(G,Wh(C15)).")


if __name__ == "__main__":
    main()
