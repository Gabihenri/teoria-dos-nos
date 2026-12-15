#!/usr/bin/env python3
"""Stage 542: explicit reflection action on the extension-class cokernel.

Coordinates are v=(d,a,b,c) for lifts satisfying
X^2=h^a, Y^3=h^b, Z^Delta=h^c, XYZ=h^d.
The reflection of the (2,3,Delta) orbifold is represented by
x -> x, y -> x y^{-1} x^{-1}, z -> x y.
Its induced lift-coordinate map is T(d,a,b,c)=(a,a,-b,Delta*d-c).
"""
from itertools import product


def add(u, v):
    return tuple(x + y for x, y in zip(u, v))


def neg(v):
    return tuple(-x for x in v)


def sub(u, v):
    return add(u, neg(v))


def T(v, delta):
    d, a, b, c = v
    return (a, a, -b, delta * d - c)


def columns(delta):
    return ((1, 2, 0, 0), (1, 0, 3, 0), (1, 0, 0, delta))


def in_lattice(v, delta):
    d, a, b, c = v
    if a % 2 or b % 3 or c % delta:
        return False
    u, w, r = a // 2, b // 3, c // delta
    return d == u + w + r


def verify_lattice(delta):
    cols = columns(delta)
    images = [T(col, delta) for col in cols]
    # T(col1)=col1+col3; T(col2)=-col2+col3; T(col3)=0.
    assert images == [
        add(cols[0], cols[2]),
        add(neg(cols[1]), cols[2]),
        (0, 0, 0, 0),
    ]


def verify_global_sign(delta):
    # Exact identity in Z^4: T(v)+v = a*col1 + d*col3.
    for d, a, b, c in product(range(-2, 3), repeat=4):
        v = (d, a, b, c)
        lhs = add(T(v, delta), v)
        rhs = add(tuple(a*x for x in columns(delta)[0]),
                  tuple(d*x for x in columns(delta)[2]))
        assert lhs == rhs
        assert in_lattice(sub(T(T(v, delta), delta), v), delta)


def verify_surgery(delta):
    for c in range(-2 * delta, 2 * delta + 1):
        e = (0, 1, -1, c)
        assert in_lattice(sub(T(e, delta), neg(e)), delta)


def main():
    for delta in range(7, 151):
        verify_lattice(delta)
        verify_global_sign(delta)
        verify_surgery(delta)
    print("Reflection preserves the lift-change lattice: PASS")
    print("Reflection acts as -identity on coker(A_Delta): PASS")
    print("Reflection squared is identity in the cokernel: PASS")
    print("Surgery class T(0,1,-1,c) = -(0,1,-1,c): PASS")
    print("Finite symbolic-grid checks Delta=7..150: PASS")
    print("Stage 542: PASS")


if __name__ == "__main__":
    main()
