#!/usr/bin/env python3
"""Exact Lyndon-basis coordinates for [meridian, longitude] in G3/G4."""
from itertools import product


def add(a, b):
    out = dict(a)
    for word, coefficient in b.items():
        out[word] = out.get(word, 0) + coefficient
    return {word: coefficient for word, coefficient in out.items() if coefficient}


def scale(a, scalar):
    return {word: scalar * coefficient for word, coefficient in a.items()
            if scalar * coefficient}


def bracket(a, b):
    out = {}
    for u, cu in a.items():
        for v, cv in b.items():
            out[u + v] = out.get(u + v, 0) + cu * cv
            out[v + u] = out.get(v + u, 0) - cu * cv
    return {word: coefficient for word, coefficient in out.items() if coefficient}


def is_lyndon(word):
    return all(word < word[i:] + word[:i] for i in range(1, len(word)))


def standard_lyndon_bracket(word):
    if len(word) == 1:
        return {word: 1}
    for suffix_length in range(len(word) - 1, 0, -1):
        u, v = word[:-suffix_length], word[-suffix_length:]
        if is_lyndon(u) and is_lyndon(v):
            return bracket(standard_lyndon_bracket(u),
                           standard_lyndon_bracket(v))
    raise AssertionError(f"No standard factorization for {word}")


def coordinates(poly, words, basis):
    remainder = dict(poly)
    coefficients = []
    for word, basis_element in zip(words, basis):
        coefficient = remainder.get(word, 0)
        coefficients.append(coefficient)
        remainder = add(remainder, scale(basis_element, -coefficient))
    assert not remainder, f"Not in the claimed basis: {remainder}"
    return coefficients


def main():
    words = [word for word in product((1, 2, 3), repeat=3)
             if is_lyndon(word)]
    expected_words = [
        (1, 1, 2), (1, 1, 3), (1, 2, 2), (1, 2, 3),
        (1, 3, 2), (1, 3, 3), (2, 2, 3), (2, 3, 3),
    ]
    assert words == expected_words
    basis = [standard_lyndon_bracket(word) for word in words]
    x = {i: {(i,): 1} for i in (1, 2, 3)}
    longitude = {
        1: bracket(x[2], x[3]),
        2: bracket(x[3], x[1]),
        3: bracket(x[1], x[2]),
    }
    expected = {
        (1, 2): (0, 0, 0, 0, 0, 0, 1, 0),
        (1, 3): (0, 0, 0, 0, 0, 0, 0, -1),
        (2, 1): (0, -1, 0, 0, 0, 0, 0, 0),
        (2, 3): (0, 0, 0, 0, 0, 1, 0, 0),
        (3, 1): (1, 0, 0, 0, 0, 0, 0, 0),
        (3, 2): (0, 0, -1, 0, 0, 0, 0, 0),
    }
    actual = {}
    for i in (1, 2, 3):
        for j in (1, 2, 3):
            if i != j:
                actual[(i, j)] = tuple(
                    coordinates(bracket(x[j], longitude[i]), words, basis)
                )
    assert actual == expected, (actual, expected)

    surviving_positions = (0, 1, 2, 5, 6, 7)
    surviving_words = tuple(words[i] for i in surviving_positions)
    assert surviving_words == (
        (1, 1, 2), (1, 1, 3), (1, 2, 2),
        (1, 3, 3), (2, 2, 3), (2, 3, 3),
    )
    reduced = [
        tuple(actual[key][i] for i in surviving_positions)
        for key in sorted(actual)
    ]
    assert all(sum(abs(c) for c in row) == 1 for row in reduced)
    assert len({next(i for i, c in enumerate(row) if c) for row in reduced}) == 6

    print("Lyndon degree-three basis:", words)
    print("Killed by peripheral relations: 123, 132")
    print("Surviving basis:", surviving_words)
    print("Six off-diagonal [X_j, L_i] classes form a signed basis.")
    for key in sorted(actual):
        print(f"[X{key[1]}, L{key[0]}] =", actual[key])


if __name__ == "__main__":
    main()
