#!/usr/bin/env python3
"""Exact weight-five lift of the Jacobi dependency for Borromean relators."""
from collections import defaultdict
from itertools import product
from functools import lru_cache

MAX_DEGREE = 5


def add(a, b):
    out = defaultdict(int)
    for word, c in a.items():
        out[word] += c
    for word, c in b.items():
        out[word] += c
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


def homogeneous(a, degree):
    return {w: c for w, c in a.items() if len(w) == degree}


def free_inverse(word):
    return tuple((g, -e) for g, e in reversed(word))


def concatenate(*words):
    return tuple(letter for word in words for letter in word)


def magnus_letter(generator, exponent):
    if exponent == 1:
        return {(): 1, (generator,): 1}
    if exponent == -1:
        return {
            (): 1,
            **{(generator,) * d: (-1) ** d
               for d in range(1, MAX_DEGREE + 1)},
        }
    raise ValueError("Exponent must be +1 or -1")


def magnus_word(word):
    result = {(): 1}
    for generator, exponent in word:
        result = multiply(result, magnus_letter(generator, exponent))
    return result


def bracket(a, b):
    return add(multiply(a, b), scale(multiply(b, a), -1))


def is_lyndon(word):
    return all(word < word[i:] + word[:i] for i in range(1, len(word)))


def lyndon_words(degree):
    return [w for w in product((1, 2, 3), repeat=degree) if is_lyndon(w)]


@lru_cache(None)
def standard_bracket(word):
    if len(word) == 1:
        return {word: 1}
    # Standard factorization: longest proper Lyndon suffix.
    for suffix_length in range(len(word) - 1, 0, -1):
        u = word[:-suffix_length]
        v = word[-suffix_length:]
        if is_lyndon(v):
            assert is_lyndon(u) and u < v
            return bracket(standard_bracket(u), standard_bracket(v))
    raise AssertionError(f"No standard factorization for {word}")


def main():
    m = {i: ((i, 1),) for i in (1, 2, 3)}
    g = {
        1: concatenate(m[2], free_inverse(m[3]),
                       free_inverse(m[2]), m[3]),
        2: concatenate(m[3], free_inverse(m[1]),
                       free_inverse(m[3]), m[1]),
        3: concatenate(m[1], free_inverse(m[2]),
                       free_inverse(m[1]), m[2]),
    }
    R = {
        i: concatenate(g[i], m[i], free_inverse(g[i]), free_inverse(m[i]))
        for i in (1, 2, 3)
    }
    ER = {i: magnus_word(R[i]) for i in (1, 2, 3)}

    P = multiply(multiply(ER[1], ER[2]), ER[3])

    def correction(j, i):
        word = concatenate(m[j], R[i], free_inverse(m[j]), free_inverse(R[i]))
        return word

    C12 = correction(1, 2)
    C21 = correction(2, 1)
    C22 = correction(2, 2)
    C31 = correction(3, 1)
    Qword = concatenate(R[1], R[2], R[3], C12,
                        free_inverse(C21), free_inverse(C22), C31)
    EQ = magnus_word(Qword)

    assert all(not homogeneous(EQ, d) for d in range(1, 5))
    assert EQ.get((), 0) == 1
    q5 = homogeneous(EQ, 5)
    assert len(q5) == 58

    words = lyndon_words(5)
    assert len(words) == 48
    residual = dict(q5)
    coordinates = {}
    for word in words:
        bword = standard_bracket(word)
        # Standard Lyndon bracketing has leading associative word 'word'
        # with coefficient +1; all remaining words are lexicographically larger.
        assert bword.get(word) == 1
        assert all(other >= word for other in bword)
        coefficient = residual.get(word, 0)
        if coefficient:
            coordinates[word] = coefficient
            residual = add(residual, scale(bword, -coefficient))
    assert not residual

    expected = {
        (1, 1, 3, 2, 2): -1,
        (1, 2, 1, 2, 3): 1,
        (1, 2, 3, 2, 2): -1,
        (1, 2, 3, 2, 3): 1,
        (1, 2, 3, 3, 2): 1,
        (1, 3, 1, 3, 2): 1,
        (1, 3, 2, 2, 2): -1,
        (1, 3, 2, 3, 2): 1,
    }
    assert coordinates == expected

    print("Magnus expansion: exact integer arithmetic through degree 5.")
    print("Q has no terms in degrees 1, 2, 3, or 4.")
    print("Q degree-five associative support:", len(q5))
    print("Lyndon basis size:", len(words))
    print("Nonzero standard Lyndon-bracket coordinates:")
    for word, coefficient in sorted(coordinates.items()):
        print(" ", "".join(map(str, word)), f"{coefficient:+d}")
    print("Final associative residual: 0")
    print("Scope: one explicit initial relation; not the full initial ideal.")


if __name__ == "__main__":
    main()
