#!/usr/bin/env python3
"""Exact free-group audit of the Borromean Hall-Witt redundancy.

Convention: [u,v] = u v u^-1 v^-1.
The script checks word identities; the implication that any one of r,s,t
follows from the other two is the Hall-Witt theorem, cited in the diary.
"""
from itertools import permutations


def red(word):
    out = []
    for g, e in word:
        if out and out[-1][0] == g and out[-1][1] == -e:
            out.pop()
        else:
            out.append((g, e))
    return tuple(out)


def inv(word):
    return tuple((g, -e) for g, e in reversed(word))


def mul(*words):
    return red(tuple(letter for word in words for letter in word))


def comm(u, v):
    return mul(u, v, inv(u), inv(v))


def cyclic(word):
    return tuple(({"m1": "m2", "m2": "m3", "m3": "m1"}[g], e)
                 for g, e in word)


m1, m2, m3 = ((("m1", 1),), (("m2", 1),), (("m3", 1),))
R2 = comm(comm(m3, inv(m1)), m2)
R1 = comm(comm(m2, inv(m3)), m1)
R3 = comm(comm(m1, inv(m2)), m3)

a, b, c = m2, m1, m3
r = comm(a, comm(c, inv(b)))
s = comm(b, comm(a, inv(c)))
t = comm(c, comm(b, inv(a)))

assert R2 == inv(r)
assert R1 == inv(s)
assert R3 == inv(t)
assert cyclic(R2) == R3
assert cyclic(R3) == R1

# The Lie initial terms: rho1=[x,[y,z]], rho2'=[y,[z,x]],
# while Suciu-Wang use r1=rho1 and r2=[z,[y,x]].
# Jacobi gives rho2' = r2-r1, an integral unimodular basis change.
print("Exact free-group identities R2=r^-1, R1=s^-1, R3=t^-1: PASS")
print("Cyclic relator symmetry R2 -> R3 -> R1: PASS")
print("Lie-relator basis change (r1,r2) -> (r1,r2-r1): determinant 1")
print("Third relator redundancy: Hall-Witt theorem (not numerical search).")
