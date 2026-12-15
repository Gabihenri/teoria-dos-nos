#!/usr/bin/env python3
"""Audit finite combinatorics for the Borromean Wirtinger spine reduction.

This script checks exact free-group substitutions and Euler-characteristic
counts. The topological spine theorem and hyperbolic asphericity are proved
in the accompanying research note, not inferred computationally.
"""

def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1][0] == letter[0] and out[-1][1] == -letter[1]:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def inverse(word):
    return tuple((g, -e) for g, e in reversed(word))


def product(*words):
    return reduce_word(tuple(letter for word in words for letter in word))


m1, m2, m3 = (((1, 1),), ((2, 1),), ((3, 1),))
n1 = product(m3, m1, inverse(m3))
n2 = product(m1, m2, inverse(m1))
n3 = product(m2, m3, inverse(m2))

R2 = product(inverse(n1), n2, n1, inverse(m2))
R3 = product(inverse(n2), n3, n2, inverse(m3))
R1 = product(inverse(n3), n1, n3, inverse(m1))

expected = {
    "R2": ((3, 1), (1, -1), (3, -1), (1, 1), (2, 1),
           (1, -1), (3, 1), (1, 1), (3, -1), (2, -1)),
    "R3": ((1, 1), (2, -1), (1, -1), (2, 1), (3, 1),
           (2, -1), (1, 1), (2, 1), (1, -1), (3, -1)),
    "R1": ((2, 1), (3, -1), (2, -1), (3, 1), (1, 1),
           (3, -1), (2, 1), (3, 1), (2, -1), (1, -1)),
}
assert R2 == expected["R2"]
assert R3 == expected["R3"]
assert R1 == expected["R1"]

cycle = {1: 2, 2: 3, 3: 1}
def cyclic_permutation(word):
    return tuple((cycle[g], e) for g, e in word)

assert cyclic_permutation(R2) == R3
assert cyclic_permutation(R3) == R1

chi_spine = 1 - 6 + 5
chi_reduced = 1 - 3 + 2
assert chi_spine == chi_reduced == 0

print("R1, R2, R3 exact free-group words: PASS")
print("Cyclic symmetry of the three relators: PASS")
print("Wirtinger spine Euler characteristic: 0")
print("Reduced two-relator complex Euler characteristic: 0")
print("Topological asphericity: established in the research note, not by code.")
