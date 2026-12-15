#!/usr/bin/env python3
"""Exact degree-two Magnus expansion for the Borromean longitudes."""
from itertools import product

def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
        if out[k] == 0:
            del out[k]
    return out

def multiply(a, b, max_degree=2):
    out = {}
    for x, cx in a.items():
        for y, cy in b.items():
            if len(x) + len(y) <= max_degree:
                out[x + y] = out.get(x + y, 0) + cx * cy
    return {k: v for k, v in out.items() if v}

def inverse_series(g, max_degree=2):
    # (1+X)^(-1) = 1-X+X^2 through degree two.
    return {(): 1, (g,): -1, (g, g): 1}

def generator_series(g):
    return {(): 1, (g,): 1}

def expand(word):
    out = {(): 1}
    for g, exponent in word:
        letter = generator_series(g) if exponent == 1 else inverse_series(g)
        out = multiply(out, letter)
    return out

def reduce_word(word):
    out = []
    for g, e in word:
        if out and out[-1] == (g, -e):
            out.pop()
        else:
            out.append((g, e))
    return tuple(out)

def inv(word):
    return tuple((g, -e) for g, e in reversed(word))

def mul_words(*words):
    return reduce_word(tuple(x for w in words for x in w))

m1, m2, m3 = (((1, 1),), ((2, 1),), ((3, 1),))
longitudes = (
    mul_words(inv(m3), m2, m3, inv(m2)),
    mul_words(inv(m1), m3, m1, inv(m3)),
    mul_words(inv(m2), m1, m2, inv(m1)),
)
expansions = tuple(expand(w) for w in longitudes)

expected = (
    {(): 1, (2, 3): 1, (3, 2): -1},
    {(): 1, (3, 1): 1, (1, 3): -1},
    {(): 1, (1, 2): 1, (2, 1): -1},
)
assert expansions == expected

# Coordinates in the ordered basis ([m1,m2], [m1,m3], [m2,m3]).
coordinates = (
    (0, 0, 1),
    (0, -1, 0),
    (1, 0, 0),
)
determinant = (
    coordinates[0][0] * (coordinates[1][1] * coordinates[2][2] - coordinates[1][2] * coordinates[2][1])
    - coordinates[0][1] * (coordinates[1][0] * coordinates[2][2] - coordinates[1][2] * coordinates[2][0])
    + coordinates[0][2] * (coordinates[1][0] * coordinates[2][1] - coordinates[1][1] * coordinates[2][0])
)
assert determinant == -1

print("Degree-two Magnus expansions verified exactly.")
print("Longitude coordinate rows:", coordinates)
print("Determinant:", determinant)
