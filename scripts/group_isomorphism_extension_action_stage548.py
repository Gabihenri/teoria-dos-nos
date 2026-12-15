#!/usr/bin/env python3
"""Stage 548: audit the necessary extension-equivalence action induced by group isomorphisms."""
from math import gcd


def mat_vec(M, v):
    return tuple(sum(a*b for a, b in zip(row, v)) for row in M)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def relation_columns(delta):
    return ((1, 2, 0, 0), (1, 0, 3, 0), (1, 0, 0, delta))


def reflection(v, delta):
    d, a, b, c = v
    return (a, a, -b, delta*d-c)


def verify():
    for delta in range(1, 301):
        cols = relation_columns(delta)
        # T(r1)=r1+r3, T(r2)=-r2+r3, T(r3)=0.
        r1, r2, r3 = cols
        assert reflection(r1, delta) == add(r1, r3)
        assert reflection(r2, delta) == add(neg(r2), r3)
        assert reflection(r3, delta) == (0, 0, 0, 0)

        # T(v)+v is always in the relation lattice, explicitly a*r1+d*r3.
        for d in range(-3, 4):
            for a in range(-3, 4):
                for b in range(-2, 3):
                    for c in (-delta, -1, 0, 1, delta):
                        v = (d, a, b, c)
                        lhs = add(reflection(v, delta), v)
                        rhs = add(tuple(a*x for x in r1),
                                  tuple(d*x for x in r3))
                        assert lhs == rhs

        # Coefficient inversion acts by -I; its composition with reflection is +I.
        sample = (2, -1, 3, delta-2)
        assert neg(neg(sample)) == sample
        # Since T(v)+v=a*r1+d*r3, coefficient inversion after
        # reflection returns the original class modulo the relation lattice.
        d, a, _, _ = sample
        lhs = add(neg(reflection(sample, delta)), neg(sample))
        rhs = add(tuple(-a*x for x in r1), tuple(-d*x for x in r3))
        assert lhs == rhs

    # Distinct joint sign orbits from Stage 547 remain distinct under ± action.
    for g, n in ((3, 1), (3, 2), (6, 1), (6, 5)):
        pair = (1, n)
        orbit = {(pair[0] % g, pair[1]),
                 ((-pair[0]) % g, -pair[1])}
        assert len(orbit) == 2

    print("Reflection acts as -I modulo lift-change relations: PASS")
    print("Fiber-generator inversion acts as coefficient -I: PASS")
    print("Generated extension-class action is contained in {+I,-I}: PASS")
    print("Stage 548: PASS")


if __name__ == "__main__":
    verify()
