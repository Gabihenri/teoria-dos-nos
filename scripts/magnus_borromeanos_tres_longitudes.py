#!/usr/bin/env python3
"""Exact truncated Magnus expansions for all three Borromean longitudes."""
from collections import defaultdict

def multiply(a, b, degree):
    out = defaultdict(int)
    for x, cx in a.items():
        for y, cy in b.items():
            z = x + y
            if len(z) <= degree:
                out[z] += cx * cy
    return {m: c for m, c in out.items() if c}

def generator(i, degree, exponent=1):
    if exponent == 1:
        return {(): 1, (i,): 1}
    if exponent == -1:
        return {(): 1, **{(i,) * k: (-1) ** k for k in range(1, degree + 1)}}
    raise ValueError("Exponent must be +1 or -1")

def expand(word, degree=4):
    result = {(): 1}
    for i, exponent in word:
        result = multiply(result, generator(i, degree, exponent), degree)
    return result

def homogeneous(poly, degree):
    return {m: c for m, c in poly.items() if len(m) == degree}

WORDS = {
    "lambda_1": [(3, -1), (2, 1), (3, 1), (2, -1)],
    "lambda_2": [(1, -1), (3, 1), (1, 1), (3, -1)],
    "lambda_3": [(2, -1), (1, 1), (2, 1), (1, -1)],
}
EXPECTED = {
    "lambda_1": {(2, 3): 1, (3, 2): -1},
    "lambda_2": {(3, 1): 1, (1, 3): -1},
    "lambda_3": {(1, 2): 1, (2, 1): -1},
}

def main():
    expansions = {name: expand(word, 4) for name, word in WORDS.items()}
    for name, poly in expansions.items():
        assert poly.get((), 0) == 1
        assert homogeneous(poly, 1) == {}
        assert homogeneous(poly, 2) == EXPECTED[name]
    print("All three exact Magnus expansions passed through degree four.")
    for name in ("lambda_1", "lambda_2", "lambda_3"):
        print(f"{name}: degree 2 = {homogeneous(expansions[name], 2)}")

if __name__ == "__main__":
    main()
