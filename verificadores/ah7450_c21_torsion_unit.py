#!/usr/bin/env python3
"""Exact certificate for AH.7.450-C21."""
from sympy import Matrix

n = 21
f1 = [1 if 0 <= i <= 7 else 0 for i in range(n)]

def cyclic_mul(a, b):
    out = [0] * n
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[(i + j) % n] += x * y
    return out

f3 = cyclic_mul(f1, f1)
f3 = [x - 3 for x in f3]
g = [-2, 4, -3, 1, 1, -3, 4, -2, -1, 3, -3, 2, 0, -3, 5, -3, 0, 2, -3, 3, -1]

def multiplication_matrix(a):
    return Matrix([[a[(i-j) % n] for j in range(n)] for i in range(n)])

assert sum(f3) == 1
assert cyclic_mul(f3, g) == [1] + [0] * (n - 1)
assert multiplication_matrix(f3).det() == 1
assert (f3[0], f3[1], f3[3], f3[20]) == (-2, -1, 1, -3)
print("AH.7.450-C21: exact inverse and determinant verified.")
