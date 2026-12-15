#!/usr/bin/env python3
"""Exact Magnus/Lyndon audit of G4/G5 for the Borromean link group."""
from itertools import combinations, product
from fractions import Fraction
from math import gcd


def add(a, b):
    out = dict(a)
    for w, c in b.items():
        out[w] = out.get(w, 0) + c
    return {w: c for w, c in out.items() if c}


def scale(a, k):
    return {w: k * c for w, c in a.items() if k * c}


def multiply(a, b, max_degree=4):
    out = {}
    for x, cx in a.items():
        for y, cy in b.items():
            if len(x) + len(y) <= max_degree:
                w = x + y
                out[w] = out.get(w, 0) + cx * cy
    return {w: c for w, c in out.items() if c}


def bracket(a, b):
    return add(multiply(a, b), scale(multiply(b, a), -1))


def is_lyndon(w):
    return all(w < w[i:] + w[:i] for i in range(1, len(w)))


def standard_lyndon_bracket(w):
    if len(w) == 1:
        return {(w[0],): 1}
    for k in range(len(w) - 1, 0, -1):
        u, v = w[:-k], w[-k:]
        if is_lyndon(u) and is_lyndon(v):
            return bracket(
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
    if exponent == -1:
        return {
            (): 1, (g,): -1, (g, g): 1,
            (g, g, g): -1, (g, g, g, g): 1,
        }
    raise ValueError("Only exponents +1 and -1 are supported")


def magnus_word(word):
    out = {(): 1}
    for g, exponent in word:
        out = multiply(out, magnus_letter(g, exponent), 4)
    return out


def homogeneous(poly, degree):
    return {w: c for w, c in poly.items() if len(w) == degree}


def coordinates(poly, words, basis):
    remainder = dict(poly)
    result = []
    for word, basis_element in zip(words, basis):
        coefficient = remainder.get(word, 0)
        result.append(coefficient)
        remainder = add(remainder, scale(basis_element, -coefficient))
    assert not remainder, f"Polynomial is not in the claimed Lyndon basis: {remainder}"
    return result


def rational_rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    rows, cols = len(a), len(a[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        divisor = a[pivot_row][col]
        a[pivot_row] = [x / divisor for x in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col]:
                factor = a[r][col]
                a[r] = [x - factor * y for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def determinant_integer(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    n = len(a)
    determinant = Fraction(1)
    sign = 1
    for k in range(n):
        pivot = next((r for r in range(k, n) if a[r][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        value = a[k][k]
        determinant *= value
        for r in range(k + 1, n):
            if a[r][k]:
                factor = a[r][k] / value
                for col in range(k + 1, n):
                    a[r][col] -= factor * a[k][col]
    determinant *= sign
    assert determinant.denominator == 1
    return determinant.numerator


def solve_square(matrix, rhs):
    augmented = [
        [Fraction(value) for value in row] + [Fraction(target)]
        for row, target in zip(matrix, rhs)
    ]
    n = len(augmented)
    for col in range(n):
        pivot = next((r for r in range(col, n) if augmented[r][col]), None)
        assert pivot is not None
        augmented[col], augmented[pivot] = augmented[pivot], augmented[col]
        divisor = augmented[col][col]
        augmented[col] = [v / divisor for v in augmented[col]]
        for row in range(n):
            if row != col and augmented[row][col]:
                factor = augmented[row][col]
                augmented[row] = [
                    u - factor * v
                    for u, v in zip(augmented[row], augmented[col])
                ]
    return [augmented[i][-1] for i in range(n)]


def main():
    m = tuple((((i, 1),)) for i in (1, 2, 3))
    g = (
        free_product(m[1], free_inverse(m[2]), free_inverse(m[1]), m[2]),
        free_product(m[2], free_inverse(m[0]), free_inverse(m[2]), m[0]),
        free_product(m[0], free_inverse(m[1]), free_inverse(m[0]), m[1]),
    )
    relators = tuple(
        free_product(g[i], m[i], free_inverse(g[i]), free_inverse(m[i]))
        for i in range(3)
    )
    magnus_relators = [magnus_word(word) for word in relators]

    x = {i: {(i,): 1} for i in (1, 2, 3)}
    r1 = bracket(x[1], bracket(x[2], x[3]))
    r2 = bracket(x[2], bracket(x[3], x[1]))
    r3 = bracket(x[3], bracket(x[1], x[2]))
    assert [homogeneous(p, 3) for p in magnus_relators] == [r1, r2, r3]
    assert add(add(r1, r2), r3) == {}

    words4 = [w for w in product((1, 2, 3), repeat=4) if is_lyndon(w)]
    assert len(words4) == 18
    basis4 = [standard_lyndon_bracket(w) for w in words4]

    relation_polys = [
        bracket(x[j], r)
        for j in (1, 2, 3)
        for r in (r1, r2)
    ]
    columns = [coordinates(p, words4, basis4) for p in relation_polys]
    matrix = [[columns[j][i] for j in range(6)] for i in range(18)]
    assert rational_rank(matrix) == 6

    pivot_rows = (3, 4, 9, 11, 12, 13)
    pivot_matrix = [[matrix[i][j] for j in range(6)] for i in pivot_rows]
    pivot_det = determinant_integer(pivot_matrix)
    assert abs(pivot_det) == 1
    survivor_rows = tuple(i for i in range(18) if i not in pivot_rows)
    survivor_words = tuple(words4[i] for i in survivor_rows)
    assert len(survivor_words) == 12

    product_magnus = multiply(
        multiply(magnus_relators[0], magnus_relators[1], 4),
        magnus_relators[2], 4
    )
    assert not homogeneous(product_magnus, 3)
    syzygy4 = homogeneous(product_magnus, 4)
    syzygy_coordinates = coordinates(syzygy4, words4, basis4)
    syzygy_coefficients = (0, -1, 1, 1, -1, 0)
    reconstructed_coordinates = [
        sum(syzygy_coefficients[j] * columns[j][i] for j in range(6))
        for i in range(18)
    ]
    assert reconstructed_coordinates == syzygy_coordinates

    def quotient_coordinates(full):
        pivot_values = [full[i] for i in pivot_rows]
        coefficients = solve_square(pivot_matrix, pivot_values)
        reduced = [
            Fraction(full[i]) - sum(
                Fraction(matrix[i][j]) * coefficients[j]
                for j in range(6)
            )
            for i in range(18)
        ]
        assert all(reduced[i] == 0 for i in pivot_rows)
        assert all(value.denominator == 1 for value in reduced)
        return [int(reduced[i]) for i in survivor_rows]

    degree_three_words = (
        (1, 1, 2), (1, 1, 3), (1, 2, 2),
        (1, 3, 3), (2, 2, 3), (2, 3, 3),
    )
    degree_three_basis = {
        word: standard_lyndon_bracket(word) for word in degree_three_words
    }
    action_columns = []
    for word in degree_three_words:
        for j in (1, 2, 3):
            full = coordinates(
                bracket(x[j], degree_three_basis[word]), words4, basis4
            )
            action_columns.append(quotient_coordinates(full))
    action_matrix = [
        [action_columns[col][row] for col in range(18)]
        for row in range(12)
    ]
    assert rational_rank(action_matrix) == 12

    print("Free Lie degree-four rank:", len(words4))
    print("Independent degree-four relations:", rational_rank(matrix))
    print("Unimodular pivot determinant:", pivot_det)
    print("Jacobi syzygy lift lies in relation span:", syzygy_coefficients)
    print("Surviving Lyndon basis size:", len(survivor_words))
    print("Meridian action rank:", rational_rank(action_matrix))
    print("Conclusion: G4/G5 is torsion-free of rank 12.")


if __name__ == "__main__":
    main()
