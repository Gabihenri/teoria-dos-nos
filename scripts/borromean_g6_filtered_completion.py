#!/usr/bin/env python3
"""Exact degree-six filtered Magnus completion and integral group-layer audit."""
from collections import defaultdict
from fractions import Fraction
from itertools import product

MAX_DEGREE = 6
ALPHABET = (1, 2, 3)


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
            if len(u) + len(v) <= MAX_DEGREE:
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


def determinant(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    n = len(a)
    result = Fraction(1)
    sign = 1
    for k in range(n):
        pivot = next((r for r in range(k, n) if a[r][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        p = a[k][k]
        result *= p
        for r in range(k + 1, n):
            if a[r][k]:
                factor = a[r][k] / p
                for c in range(k + 1, n):
                    a[r][c] -= factor * a[k][c]
    result *= sign
    assert result.denominator == 1
    return result.numerator


def cat(*words):
    return tuple(letter for word in words for letter in word)


def inverse_word(word):
    return tuple((g, -e) for g, e in reversed(word))


def group_commutator(a, b):
    return cat(a, b, inverse_word(a), inverse_word(b))


def magnus_letter(g, exponent):
    if exponent == 1:
        return {(): 1, (g,): 1}
    if exponent == -1:
        return {(): 1, **{(g,) * d: (-1) ** d
                          for d in range(1, MAX_DEGREE + 1)}}
    raise ValueError(exponent)


def magnus_word(word):
    result = {(): 1}
    for g, exponent in word:
        result = multiply(result, magnus_letter(g, exponent))
    return result


def homogeneous(poly, degree):
    return {w: c for w, c in poly.items() if len(w) == degree and c}


def coordinates(poly, words, basis):
    remainder = dict(poly)
    result = []
    for word, element in zip(words, basis):
        coefficient = remainder.get(word, 0)
        result.append(coefficient)
        remainder = add(remainder, scale(element, -coefficient))
    assert not remainder, remainder
    return result


def main():
    m = {i: ((i, 1),) for i in ALPHABET}
    conjugators = {
        1: cat(m[2], inverse_word(m[3]), inverse_word(m[2]), m[3]),
        2: cat(m[3], inverse_word(m[1]), inverse_word(m[3]), m[1]),
        3: cat(m[1], inverse_word(m[2]), inverse_word(m[1]), m[2]),
    }
    relators = {
        i: cat(conjugators[i], m[i],
               inverse_word(conjugators[i]), inverse_word(m[i]))
        for i in ALPHABET
    }
    expansions = {
        i: {w: c for w, c in magnus_word(relators[i]).items() if w}
        for i in ALPHABET
    }
    assert all(min(map(len, p)) == 3 for p in expansions.values())

    multipliers = []
    for i in ALPHABET:
        for left_degree in range(4):
            for u in product(ALPHABET, repeat=left_degree):
                for right_degree in range(4 - left_degree):
                    for v in product(ALPHABET, repeat=right_degree):
                        multipliers.append((i, u, v))
    assert len(multipliers) == 426

    low_words = [
        w for d in range(6) for w in product(ALPHABET, repeat=d)
    ]
    high_words = list(product(ALPHABET, repeat=6))
    low_index = {w: i for i, w in enumerate(low_words)}
    high_index = {w: i for i, w in enumerate(high_words)}

    low_columns = []
    total_columns = []
    for i, u, v in multipliers:
        p = multiply(multiply({u: 1}, expansions[i]), {v: 1})
        low = {low_index[w]: c for w, c in p.items() if len(w) <= 5}
        high = {len(low_words) + high_index[w]: c
                for w, c in p.items() if len(w) == 6}
        low_columns.append(low)
        total_columns.append({**low, **high})

    rank_low = sparse_rank(low_columns)
    rank_total = sparse_rank(total_columns)
    initial_rank = rank_total - rank_low
    assert (rank_low, rank_total, initial_rank) == (68, 280, 212)

    lyndon = [w for w in high_words if is_lyndon(w)]
    assert len(lyndon) == 116
    lie_columns = []
    for w in lyndon:
        p = standard_bracket(w)
        lie_columns.append({
            len(low_words) + high_index[z]: c for z, c in p.items()
        })

    rank_block = sparse_rank(total_columns + lie_columns)
    sum_rank = rank_block - rank_low
    intersection = initial_rank + len(lyndon) - sum_rank
    assert (rank_block, sum_rank, intersection) == (345, 277, 51)

    x = {i: {(i,): 1} for i in ALPHABET}
    r1 = bracket(x[1], bracket(x[2], x[3]))
    r2 = bracket(x[2], bracket(x[3], x[1]))
    l2 = [
        bracket(x[1], x[2]),
        bracket(x[1], x[3]),
        bracket(x[2], x[3]),
    ]
    s5 = [bracket(x[j], r) for j in ALPHABET for r in (r1, r2)]
    leaders5 = [bracket(a, r) for a in l2 for r in (r1, r2)]
    leaders5 += [bracket(x[k], sij) for k in ALPHABET for sij in s5]

    lifts5 = [
        group_commutator(group_commutator(m[a], m[b]), relators[i])
        for a, b in ((1, 2), (1, 3), (2, 3))
        for i in (1, 2)
    ]
    lifts5 += [
        group_commutator(m[k], group_commutator(m[j], relators[i]))
        for k in ALPHABET for j in ALPHABET for i in (1, 2)
    ]
    assert len(lifts5) == len(leaders5) == 24
    for word, leader in zip(lifts5, leaders5):
        expansion = magnus_word(word)
        assert not any(len(w) < 5 and c for w, c in expansion.items())
        assert homogeneous(expansion, 5) == leader

    lifts6 = [
        group_commutator(m[k], word)
        for k in ALPHABET for word in lifts5
    ]
    leaders6 = [
        bracket(x[k], leader)
        for k in ALPHABET for leader in leaders5
    ]
    assert len(lifts6) == len(leaders6) == 72
    for word, leader in zip(lifts6, leaders6):
        expansion = magnus_word(word)
        assert not any(len(w) < 6 and c for w, c in expansion.items())
        assert homogeneous(expansion, 6) == leader

    basis6 = [standard_bracket(w) for w in lyndon]
    candidate_columns = [
        coordinates(p, lyndon, basis6) for p in leaders6
    ]
    candidate_matrix = [
        {i: column[i] for i in range(116) if column[i]}
        for column in candidate_columns
    ]
    candidate_rank = sparse_rank(candidate_matrix)
    assert candidate_rank == 51

    selected_rows = [
        3,4,10,11,14,15,20,21,29,30,31,32,33,34,36,37,39,40,41,
        42,43,44,54,55,57,58,61,62,74,75,76,77,78,79,80,81,82,
        83,84,85,86,87,90,91,92,93,94,95,96,97,98
    ]
    selected_columns = [
        0,1,2,3,4,5,6,7,8,9,10,11,14,15,16,17,22,23,24,25,26,27,
        28,29,30,31,32,33,34,35,38,39,40,41,46,47,48,50,51,52,53,
        54,55,58,59,62,63,64,65,70,71
    ]
    minor = [
        [candidate_columns[j][i] for j in selected_columns]
        for i in selected_rows
    ]
    det = determinant(minor)
    assert det == 1

    survivor_words = [
        "".join(map(str, w)) for i, w in enumerate(lyndon)
        if i not in set(selected_rows)
    ]
    assert len(survivor_words) == 65

    print("Two-sided monomial multipliers:", len(multipliers))
    print("Low-degree constraint rank:", rank_low)
    print("Combined truncated ideal rank:", rank_total)
    print("Degree-six associative initial rank:", initial_rank)
    print("Degree-six free Lie dimension:", len(lyndon))
    print("Rank of initial-space plus Lie-space:", sum_rank)
    print("Lie intersection dimension:", intersection)
    print("Actual normal-closure lifts checked:", len(lifts6))
    print("All degree-six Magnus leaders match: verified")
    print("Candidate Lie relation rank:", candidate_rank)
    print("Unimodular 51x51 minor determinant:", det)
    print("Integral quotient basis size:", len(survivor_words))
    print("Surviving Lyndon words:", " ".join(survivor_words))


if __name__ == "__main__":
    main()
