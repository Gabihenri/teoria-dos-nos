#!/usr/bin/env python3
"""Exact degree-three audit for the Borromean link group."""
from itertools import combinations, product
from math import gcd


def add(a, b):
    out = dict(a)
    for w, c in b.items():
        out[w] = out.get(w, 0) + c
    return {w: c for w, c in out.items() if c}


def scale(a, k):
    return {w: k * c for w, c in a.items() if k * c}


def multiply(a, b, max_degree=3):
    out = {}
    for x, cx in a.items():
        for y, cy in b.items():
            if len(x) + len(y) <= max_degree:
                w = x + y
                out[w] = out.get(w, 0) + cx * cy
    return {w: c for w, c in out.items() if c}


def lie_bracket(a, b):
    return add(multiply(a, b), scale(multiply(b, a), -1))


def is_lyndon(w):
    return all(w < w[i:] + w[:i] for i in range(1, len(w)))


def standard_lyndon_bracket(w):
    if len(w) == 1:
        return {(w[0],): 1}
    for k in range(len(w) - 1, 0, -1):
        u, v = w[:-k], w[-k:]
        if is_lyndon(u) and is_lyndon(v):
            return lie_bracket(
                standard_lyndon_bracket(u),
                standard_lyndon_bracket(v),
            )
    raise AssertionError(f"No standard Lyndon factorization for {w}")


def free_inverse(word):
    return tuple((g, -e) for g, e in reversed(word))


def free_product(*words):
    return tuple(letter for word in words for letter in word)


def magnus_letter(g, exponent):
    if exponent == 1:
        return {(): 1, (g,): 1}
    return {(): 1, (g,): -1, (g, g): 1, (g, g, g): -1}


def magnus_word(word):
    out = {(): 1}
    for g, exponent in word:
        out = multiply(out, magnus_letter(g, exponent), 3)
    return out


def homogeneous(poly, degree):
    return {w: c for w, c in poly.items() if len(w) == degree}


m = tuple((((i, 1),)) for i in (1, 2, 3))
g_words = (
    free_product(m[1], free_inverse(m[2]), free_inverse(m[1]), m[2]),
    free_product(m[2], free_inverse(m[0]), free_inverse(m[2]), m[0]),
    free_product(m[0], free_inverse(m[1]), free_inverse(m[0]), m[1]),
)
relators = tuple(
    free_product(g_words[i], m[i], free_inverse(g_words[i]), free_inverse(m[i]))
    for i in range(3)
)
initial_forms = tuple(homogeneous(magnus_word(w), 3) for w in relators)

X = {i: {(i,): 1} for i in (1, 2, 3)}
r1 = lie_bracket(X[1], lie_bracket(X[2], X[3]))
r2 = lie_bracket(X[2], lie_bracket(X[3], X[1]))
r3 = lie_bracket(X[3], lie_bracket(X[1], X[2]))
assert initial_forms == (r1, r2, r3)
assert add(add(r1, r2), r3) == {}

all_words = list(product((1, 2, 3), repeat=3))
lyndon_words = [w for w in all_words if is_lyndon(w)]
assert lyndon_words == [
    (1, 1, 2), (1, 1, 3), (1, 2, 2), (1, 2, 3),
    (1, 3, 2), (1, 3, 3), (2, 2, 3), (2, 3, 3),
]
basis = [standard_lyndon_bracket(w) for w in lyndon_words]
by_word = dict(zip(lyndon_words, basis))
b123, b132 = by_word[(1, 2, 3)], by_word[(1, 3, 2)]
assert r1 == b123
assert r2 == b132
assert r3 == add(scale(b123, -1), scale(b132, -1))

# Rows are Lyndon basis elements; columns are r1, r2, r3.
columns = (
    (0, 0, 0, 1, 0, 0, 0, 0),
    (0, 0, 0, 0, 1, 0, 0, 0),
    (0, 0, 0, -1, -1, 0, 0, 0),
)
assert columns[0][3] * columns[1][4] - columns[0][4] * columns[1][3] == 1

matrix_rows = [[columns[j][i] for j in range(3)] for i in range(8)]
minors = []
for rows in combinations(range(8), 2):
    for cols in combinations(range(3), 2):
        a, b = matrix_rows[rows[0]][cols[0]], matrix_rows[rows[0]][cols[1]]
        c, d = matrix_rows[rows[1]][cols[0]], matrix_rows[rows[1]][cols[1]]
        det = a * d - b * c
        if det:
            minors.append(abs(det))
assert minors
gcd_maximal_minors = 0
for value in minors:
    gcd_maximal_minors = gcd(gcd_maximal_minors, value)
assert gcd_maximal_minors == 1

print("Magnus initial forms match the three Lie relators.")
print("Witt/Lyndon degree-three dimension: 8")
print("Relation rank: 2")
print("GCD of maximal minors: 1 (primitive relation lattice)")
print("Conclusion: G3/G4 is torsion-free of rank 6.")
