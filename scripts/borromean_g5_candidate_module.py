#!/usr/bin/env python3
"""Exact degree-five candidate relation module for the Borromean link group."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product

DEGREE = 5


def add(a, b):
    out = defaultdict(int)
    for w, c in a.items():
        out[w] += c
    for w, c in b.items():
        out[w] += c
    return {w: c for w, c in out.items() if c}


def scale(a, k):
    return {w: k * c for w, c in a.items() if k * c}


def multiply(a, b):
    out = defaultdict(int)
    for u, cu in a.items():
        for v, cv in b.items():
            if len(u) + len(v) <= DEGREE:
                out[u + v] += cu * cv
    return {w: c for w, c in out.items() if c}


def bracket(a, b):
    return add(multiply(a, b), scale(multiply(b, a), -1))


def is_lyndon(w):
    return all(w < w[i:] + w[:i] for i in range(1, len(w)))


@lru_cache(None)
def standard_bracket(w):
    if len(w) == 1:
        return {w: 1}
    for k in range(len(w) - 1, 0, -1):
        u, v = w[:-k], w[-k:]
        if is_lyndon(v):
            assert is_lyndon(u) and u < v
            return bracket(standard_bracket(u), standard_bracket(v))
    raise AssertionError(w)


def coordinates(poly, words, basis):
    remainder = dict(poly)
    result = []
    for word, element in zip(words, basis):
        coefficient = remainder.get(word, 0)
        result.append(coefficient)
        remainder = add(remainder, scale(element, -coefficient))
    assert not remainder
    return result


def rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    pivot_row = 0
    for column in range(len(a[0])):
        pivot = next((r for r in range(pivot_row, len(a))
                      if a[r][column]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        divisor = a[pivot_row][column]
        a[pivot_row] = [x / divisor for x in a[pivot_row]]
        for r in range(len(a)):
            if r != pivot_row and a[r][column]:
                factor = a[r][column]
                a[r] = [x - factor * y
                        for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == len(a):
            break
    return pivot_row


def determinant(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    n = len(a)
    value = Fraction(1)
    sign = 1
    for k in range(n):
        pivot = next((r for r in range(k, n) if a[r][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        p = a[k][k]
        value *= p
        for r in range(k + 1, n):
            if a[r][k]:
                factor = a[r][k] / p
                for c in range(k + 1, n):
                    a[r][c] -= factor * a[k][c]
    value *= sign
    assert value.denominator == 1
    return value.numerator


def solve_square(matrix, rhs):
    a = [[Fraction(x) for x in row] + [Fraction(y)]
         for row, y in zip(matrix, rhs)]
    n = len(a)
    for c in range(n):
        pivot = next((r for r in range(c, n) if a[r][c]), None)
        assert pivot is not None
        a[c], a[pivot] = a[pivot], a[c]
        divisor = a[c][c]
        a[c] = [x / divisor for x in a[c]]
        for r in range(n):
            if r != c and a[r][c]:
                factor = a[r][c]
                a[r] = [x - factor * y for x, y in zip(a[r], a[c])]
    return [a[i][-1] for i in range(n)]


def main():
    x = {i: {(i,): 1} for i in (1, 2, 3)}
    r1 = bracket(x[1], bracket(x[2], x[3]))
    r2 = bracket(x[2], bracket(x[3], x[1]))
    r3 = bracket(x[3], bracket(x[1], x[2]))
    assert add(add(r1, r2), r3) == {}

    L2 = [bracket(x[1], x[2]), bracket(x[1], x[3]),
          bracket(x[2], x[3])]
    S = [bracket(x[j], r) for j in (1, 2, 3) for r in (r1, r2)]
    candidates = [bracket(a, r) for a in L2 for r in (r1, r2)]
    candidates += [bracket(x[j], s) for j in (1, 2, 3) for s in S]

    words5 = [w for w in product((1, 2, 3), repeat=5) if is_lyndon(w)]
    assert len(words5) == 48
    basis5 = [standard_bracket(w) for w in words5]
    columns = [coordinates(p, words5, basis5) for p in candidates]
    matrix = [[columns[j][i] for j in range(len(columns))]
              for i in range(48)]
    assert len(candidates) == 24
    assert rank(matrix) == 18

    selected_columns = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11,
                        14, 15, 16, 17, 22, 23]
    pivot_rows = [3, 4, 10, 11, 14, 15, 19, 20, 27, 28, 29,
                  30, 31, 32, 34, 35, 36, 37]
    minor = [[matrix[i][j] for j in selected_columns]
             for i in pivot_rows]
    assert determinant(minor) == 1

    def inv_word(word):
        return tuple((g, -e) for g, e in reversed(word))

    def cat(*words):
        return tuple(letter for word in words for letter in word)

    def magnus_letter(g, exponent):
        if exponent == 1:
            return {(): 1, (g,): 1}
        return {(): 1, **{(g,) * d: (-1) ** d
                          for d in range(1, DEGREE + 1)}}

    def magnus_word(word):
        result = {(): 1}
        for g, exponent in word:
            result = multiply(result, magnus_letter(g, exponent))
        return result

    m = {i: ((i, 1),) for i in (1, 2, 3)}
    conjugators = {
        1: cat(m[2], inv_word(m[3]), inv_word(m[2]), m[3]),
        2: cat(m[3], inv_word(m[1]), inv_word(m[3]), m[1]),
        3: cat(m[1], inv_word(m[2]), inv_word(m[1]), m[2]),
    }
    relators = {
        i: cat(conjugators[i], m[i], inv_word(conjugators[i]),
               inv_word(m[i]))
        for i in (1, 2, 3)
    }

    def correction(j, i):
        return cat(m[j], relators[i], inv_word(m[j]),
                   inv_word(relators[i]))

    c12 = correction(1, 2)
    c21 = correction(2, 1)
    c22 = correction(2, 2)
    c31 = correction(3, 1)
    qword = cat(relators[1], relators[2], relators[3], c12,
                inv_word(c21), inv_word(c22), c31)
    eq = magnus_word(qword)
    assert all(not {w: c for w, c in eq.items() if len(w) == d}
               for d in range(1, 5))
    q5 = {w: c for w, c in eq.items() if len(w) == 5}
    q_coordinates = coordinates(q5, words5, basis5)

    selected_matrix = [[matrix[i][j] for j in selected_columns]
                       for i in pivot_rows]
    coefficients = solve_square(
        selected_matrix, [q_coordinates[i] for i in pivot_rows]
    )
    assert all(c.denominator == 1 for c in coefficients)
    for i in range(48):
        reconstructed = sum(
            matrix[i][j] * coefficients[k]
            for k, j in enumerate(selected_columns)
        )
        assert reconstructed == q_coordinates[i]

    print("Lyndon degree-five basis:", len(words5))
    print("Candidate generators: 6 from [L2,r_i] + 18 from [X_j,s_k]")
    print("Candidate matrix dimensions: 48 x 24")
    print("Exact rational rank:", rank(matrix))
    print("Unimodular 18x18 minor:", determinant(minor))
    print("Candidate lattice is primitive: verified")
    print("Etapa-195 lift belongs to candidate lattice: verified")
    print("Integral coefficients:", [int(c) for c in coefficients])
    print("Scope: candidate submodule only; completeness of initial ideal open.")


if __name__ == "__main__":
    main()
