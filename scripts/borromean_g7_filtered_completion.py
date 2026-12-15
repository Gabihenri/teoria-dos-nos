#!/usr/bin/env python3
"""Exact degree-seven Magnus completion for the Borromean rings group.

Requires SymPy for the integral Smith normal form certificate:
    python -m pip install sympy
All group-word expansions, ranks, and Lie coordinates are exact.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

DEGREE = 7
LETTERS = (1, 2, 3)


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


def standard_bracket(w):
    if len(w) == 1:
        return {w: 1}
    for k in range(len(w) - 1, 0, -1):
        u, v = w[:-k], w[-k:]
        if is_lyndon(v):
            assert is_lyndon(u) and u < v
            return bracket(standard_bracket(u), standard_bracket(v))
    raise AssertionError(w)


def sparse_rank(columns):
    pivots = {}
    for column in columns:
        vector = {i: Fraction(c) for i, c in column.items() if c}
        while vector:
            pivot = min(vector)
            if pivot not in pivots:
                divisor = vector[pivot]
                pivots[pivot] = {
                    i: value / divisor
                    for i, value in vector.items() if value
                }
                break
            factor = vector[pivot]
            for i, value in pivots[pivot].items():
                new_value = vector.get(i, Fraction(0)) - factor * value
                if new_value:
                    vector[i] = new_value
                elif i in vector:
                    del vector[i]
    return len(pivots)


def concatenate(*words):
    return tuple(letter for word in words for letter in word)


def inverse_word(word):
    return tuple((g, -e) for g, e in reversed(word))


def group_commutator(a, b):
    return concatenate(a, b, inverse_word(a), inverse_word(b))


def magnus_letter(g, exponent):
    if exponent == 1:
        return {(): 1, (g,): 1}
    if exponent == -1:
        # E(m_g^{-1}) = 1 - X_g + X_g^2 - ...; tuple keys
        # must be inserted as mapping entries, not expanded as kwargs.
        result = {(): 1}
        for degree in range(1, DEGREE + 1):
            result[(g,) * degree] = (-1) ** degree
        return result
    raise ValueError(exponent)


def magnus_word(word):
    result = {(): 1}
    for g, exponent in word:
        result = multiply(result, magnus_letter(g, exponent))
    return result


def homogeneous(poly, degree):
    return {w: c for w, c in poly.items() if len(w) == degree and c}


def lie_coordinates(poly, words, basis):
    remainder = dict(poly)
    coordinates = []
    for word, element in zip(words, basis):
        coefficient = remainder.get(word, 0)
        coordinates.append(coefficient)
        if coefficient:
            remainder = add(remainder, scale(element, -coefficient))
    assert not remainder, remainder
    return coordinates


def main():
    m = {i: ((i, 1),) for i in LETTERS}
    conjugator = {
        1: concatenate(m[2], inverse_word(m[3]), inverse_word(m[2]), m[3]),
        2: concatenate(m[3], inverse_word(m[1]), inverse_word(m[3]), m[1]),
        3: concatenate(m[1], inverse_word(m[2]), inverse_word(m[1]), m[2]),
    }
    relators = {
        i: concatenate(conjugator[i], m[i],
                       inverse_word(conjugator[i]), inverse_word(m[i]))
        for i in LETTERS
    }
    f = {
        i: {w: c for w, c in magnus_word(relators[i]).items() if w}
        for i in LETTERS
    }
    assert all(min(map(len, p)) == 3 for p in f.values())

    multipliers = []
    for i in LETTERS:
        for left_degree in range(5):
            for u in product(LETTERS, repeat=left_degree):
                for right_degree in range(5 - left_degree):
                    for v in product(LETTERS, repeat=right_degree):
                        multipliers.append((i, u, v))
    assert len(multipliers) == 1641

    low_words = [
        w for degree in range(7)
        for w in product(LETTERS, repeat=degree)
    ]
    degree_seven_words = list(product(LETTERS, repeat=7))
    low_index = {w: i for i, w in enumerate(low_words)}
    high_index = {w: i for i, w in enumerate(degree_seven_words)}

    low_columns, total_columns = [], []
    for i, u, v in multipliers:
        p = multiply(multiply({u: 1}, f[i]), {v: 1})
        low = {low_index[w]: c for w, c in p.items() if len(w) <= 6}
        high = {
            len(low_words) + high_index[w]: c
            for w, c in p.items() if len(w) == 7
        }
        low_columns.append(low)
        total_columns.append({**low, **high})

    rank_low = sparse_rank(low_columns)
    rank_total = sparse_rank(total_columns)
    associative_initial_rank = rank_total - rank_low
    assert (rank_low, rank_total, associative_initial_rank) == (280, 1054, 774)

    lyndon = [w for w in degree_seven_words if is_lyndon(w)]
    assert len(lyndon) == 312
    lie_basis = [standard_bracket(w) for w in lyndon]
    lie_columns = [
        {len(low_words) + high_index[w]: c for w, c in element.items()}
        for element in lie_basis
    ]

    combined_rank = sparse_rank(total_columns + lie_columns) - rank_low
    lie_intersection_dimension = (
        associative_initial_rank + len(lyndon) - combined_rank
    )
    assert (combined_rank, lie_intersection_dimension) == (936, 150)

    x = {i: {(i,): 1} for i in LETTERS}
    r1 = bracket(x[1], bracket(x[2], x[3]))
    r2 = bracket(x[2], bracket(x[3], x[1]))
    degree_two = [
        bracket(x[1], x[2]),
        bracket(x[1], x[3]),
        bracket(x[2], x[3]),
    ]
    degree_three = [
        bracket(x[j], r) for j in LETTERS for r in (r1, r2)
    ]
    leaders5 = [bracket(a, r) for a in degree_two for r in (r1, r2)]
    leaders5 += [
        bracket(x[k], s) for k in LETTERS for s in degree_three
    ]

    lifts5 = [
        group_commutator(group_commutator(m[a], m[b]), relators[i])
        for a, b in ((1, 2), (1, 3), (2, 3))
        for i in (1, 2)
    ]
    lifts5 += [
        group_commutator(m[k], group_commutator(m[j], relators[i]))
        for k in LETTERS for j in LETTERS for i in (1, 2)
    ]
    assert len(lifts5) == len(leaders5) == 24
    for word, leader in zip(lifts5, leaders5):
        expansion = magnus_word(word)
        assert not any(len(w) < 5 and c for w, c in expansion.items() if w)
        assert homogeneous(expansion, 5) == leader

    lifts6 = [
        group_commutator(m[k], word)
        for k in LETTERS for word in lifts5
    ]
    leaders6 = [
        bracket(x[k], leader)
        for k in LETTERS for leader in leaders5
    ]
    lifts7 = [
        group_commutator(m[k], word)
        for k in LETTERS for word in lifts6
    ]
    leaders7 = [
        bracket(x[k], leader)
        for k in LETTERS for leader in leaders6
    ]
    assert len(lifts6) == 72 and len(lifts7) == 216

    for word, leader in zip(lifts7, leaders7):
        expansion = magnus_word(word)
        assert not any(len(w) < 7 and c for w, c in expansion.items() if w)
        assert homogeneous(expansion, 7) == leader

    candidate_columns = [
        lie_coordinates(p, lyndon, lie_basis) for p in leaders7
    ]
    candidate_matrix = Matrix(
        312, 216, lambda i, j: candidate_columns[j][i]
    )
    candidate_rank = candidate_matrix.rank()
    assert candidate_rank == 150

    diagonal = smith_normal_form(candidate_matrix, domain=ZZ)
    nonzero_diagonal = [
        abs(int(diagonal[i, i]))
        for i in range(min(diagonal.rows, diagonal.cols))
        if diagonal[i, i] != 0
    ]
    assert len(nonzero_diagonal) == 150
    assert all(value == 1 for value in nonzero_diagonal)
    assert all(
        diagonal[i, j] == 0
        for i in range(diagonal.rows)
        for j in range(diagonal.cols)
        if i != j
    )

    print("Two-sided monomial multipliers:", len(multipliers))
    print("Low-degree constraint rank:", rank_low)
    print("Combined truncated ideal rank:", rank_total)
    print("Degree-seven associative initial rank:", associative_initial_rank)
    print("Degree-seven free Lie dimension:", len(lyndon))
    print("Rank of initial-space plus Lie-space:", combined_rank)
    print("Lie intersection dimension:", lie_intersection_dimension)
    print("Actual degree-seven normal-closure lifts:", len(lifts7))
    print("All 216 Magnus leading terms match: verified")
    print("Integral lift matrix shape:", candidate_matrix.shape)
    print("Integral lift matrix rank:", candidate_rank)
    print("Nonzero Smith invariant factors:", len(nonzero_diagonal))
    print("All nonzero Smith invariant factors equal one: verified")
    print("Free quotient rank:", len(lyndon) - candidate_rank)


if __name__ == "__main__":
    main()
