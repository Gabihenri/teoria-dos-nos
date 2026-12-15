#!/usr/bin/env python3
"""Independent degree-five group-word lift and integral-basis audit."""
from itertools import product

from borromean_g5_candidate_module import (
    bracket, coordinates, determinant, is_lyndon, multiply, rank,
    standard_bracket,
)

MAX_DEGREE = 5
ALPHABET = (1, 2, 3)


def cat(*words):
    return tuple(letter for word in words for letter in word)


def inv_word(word):
    return tuple((g, -e) for g, e in reversed(word))


def group_commutator(a, b):
    return cat(a, b, inv_word(a), inv_word(b))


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


def main():
    m = {i: ((i, 1),) for i in ALPHABET}
    g = {
        1: cat(m[2], inv_word(m[3]), inv_word(m[2]), m[3]),
        2: cat(m[3], inv_word(m[1]), inv_word(m[3]), m[1]),
        3: cat(m[1], inv_word(m[2]), inv_word(m[1]), m[2]),
    }
    relators = {
        i: cat(g[i], m[i], inv_word(g[i]), inv_word(m[i]))
        for i in ALPHABET
    }

    x = {i: {(i,): 1} for i in ALPHABET}
    r1 = bracket(x[1], bracket(x[2], x[3]))
    r2 = bracket(x[2], bracket(x[3], x[1]))
    l2 = [
        bracket(x[1], x[2]),
        bracket(x[1], x[3]),
        bracket(x[2], x[3]),
    ]
    s = [bracket(x[j], r) for j in ALPHABET for r in (r1, r2)]
    candidates = [bracket(a, r) for a in l2 for r in (r1, r2)]
    candidates += [
        bracket(x[k], sij)
        for k in ALPHABET for sij in s
    ]
    assert len(candidates) == 24

    lifts = [
        group_commutator(group_commutator(m[a], m[b]), relators[i])
        for a, b in ((1, 2), (1, 3), (2, 3))
        for i in (1, 2)
    ]
    lifts += [
        group_commutator(m[k], group_commutator(m[j], relators[i]))
        for k in ALPHABET for j in ALPHABET for i in (1, 2)
    ]
    assert len(lifts) == 24

    for index, (word, candidate) in enumerate(zip(lifts, candidates)):
        expansion = magnus_word(word)
        assert not any(len(w) < 5 and c for w, c in expansion.items()), index
        assert homogeneous(expansion, 5) == candidate, index

    words5 = [
        w for w in product(ALPHABET, repeat=5) if is_lyndon(w)
    ]
    assert len(words5) == 48
    basis5 = [standard_bracket(w) for w in words5]
    columns = [coordinates(p, words5, basis5) for p in candidates]
    matrix = [
        [columns[j][i] for j in range(24)]
        for i in range(48)
    ]
    assert rank(matrix) == 18

    selected_columns = [
        0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14, 15, 16, 17, 22, 23
    ]
    selected_words = [
        (1,1,1,2,3), (1,1,1,3,2), (1,1,2,3,2), (1,1,2,3,3),
        (1,1,3,2,2), (1,1,3,2,3), (1,2,1,2,3), (1,2,1,3,2),
        (1,2,3,1,3), (1,2,3,2,2), (1,2,3,2,3), (1,2,3,3,2),
        (1,2,3,3,3), (1,3,1,3,2), (1,3,2,2,2), (1,3,2,2,3),
        (1,3,2,3,2), (1,3,2,3,3),
    ]
    word_index = {w: i for i, w in enumerate(words5)}
    rows = [word_index[w] for w in selected_words]
    minor = [
        [matrix[i][j] for j in selected_columns]
        for i in rows
    ]
    det = determinant(minor)
    assert det == 1

    selected_set = set(selected_words)
    survivors = [
        "".join(map(str, w)) for w in words5 if w not in selected_set
    ]
    assert len(survivors) == 30

    print("Actual normal-closure lifts checked:", len(lifts))
    print("All Magnus terms below degree five vanish: verified")
    print("All 24 degree-five terms match the Lie candidates: verified")
    print("Lyndon degree-five basis:", len(words5))
    print("Relation matrix rank:", rank(matrix))
    print("Unimodular minor determinant:", det)
    print("Integral quotient basis size:", len(survivors))
    print("Surviving Lyndon words:", " ".join(survivors))


if __name__ == "__main__":
    main()
