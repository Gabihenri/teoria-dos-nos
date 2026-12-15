#!/usr/bin/env python3
"""Exact free-group checks for the Borromean Wirtinger Tietze elimination."""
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

cycle = {1: 2, 2: 3, 3: 1}
def cyclic_permutation(word):
    return tuple((cycle[g], e) for g, e in word)

assert cyclic_permutation(R2) == R3
assert cyclic_permutation(R3) == R1
assert len(R1) == len(R2) == len(R3) == 10

longitudes = {
    "lambda_1": product(inverse(m3), n3),
    "lambda_2": product(inverse(m1), n1),
    "lambda_3": product(inverse(m2), n2),
}
expected = {
    "lambda_1": ((3, -1), (2, 1), (3, 1), (2, -1)),
    "lambda_2": ((1, -1), (3, 1), (1, 1), (3, -1)),
    "lambda_3": ((2, -1), (1, 1), (2, 1), (1, -1)),
}
assert longitudes == expected

print("Tietze substitutions, cyclic relators, and peripheral words verified.")
print("Reduced relator lengths:", len(R1), len(R2), len(R3))
