#!/usr/bin/env python3
"""Exact degree-six lifts of the six Jacobi syzygies for Borromean relators."""
from collections import defaultdict

MAX_DEGREE = 6


def add(a, b):
    out = defaultdict(int)
    for w, c in a.items():
        out[w] += c
    for w, c in b.items():
        out[w] += c
    return {w: c for w, c in out.items() if c}


def multiply(a, b):
    out = defaultdict(int)
    for u, cu in a.items():
        for v, cv in b.items():
            if len(u) + len(v) <= MAX_DEGREE:
                out[u + v] += cu * cv
    return {w: c for w, c in out.items() if c}


def free_inverse(word):
    return tuple((g, -e) for g, e in reversed(word))


def concatenate(*words):
    return tuple(letter for word in words for letter in word)


def group_commutator(a, b):
    return concatenate(a, b, free_inverse(a), free_inverse(b))


def magnus_letter(g, exponent):
    if exponent == 1:
        return {(): 1, (g,): 1}
    if exponent == -1:
        return {(): 1, **{(g,) * d: (-1) ** d
                          for d in range(1, MAX_DEGREE + 1)}}
    raise ValueError("Exponent must be +1 or -1")


def magnus_word(word):
    result = {(): 1}
    for g, exponent in word:
        result = multiply(result, magnus_letter(g, exponent))
    return result


def homogeneous(poly, degree):
    return {w: c for w, c in poly.items() if len(w) == degree}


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
        i: concatenate(g[i], m[i], free_inverse(g[i]),
                       free_inverse(m[i]))
        for i in (1, 2, 3)
    }

    summary = []
    for a, b in ((1, 2), (1, 3), (2, 3)):
        for i in (1, 2):
            t1 = group_commutator(group_commutator(m[a], m[b]), R[i])
            t2 = group_commutator(m[a],
                                  group_commutator(m[b], R[i]))
            t3 = group_commutator(m[b],
                                  group_commutator(m[a], R[i]))
            lift = concatenate(t1, free_inverse(t2), t3)
            expansion = magnus_word(lift)
            assert all(not homogeneous(expansion, d)
                       for d in range(1, 6))
            degree_six = homogeneous(expansion, 6)
            assert degree_six
            summary.append((a, b, i, len(degree_six),
                            max(abs(c) for c in degree_six.values()),
                            sum(abs(c) for c in degree_six.values())))

    expected = [
        (1, 2, 1, 50, 2, 60),
        (1, 2, 2, 50, 2, 60),
        (1, 3, 1, 50, 2, 60),
        (1, 3, 2, 48, 1, 48),
        (2, 3, 1, 48, 1, 48),
        (2, 3, 2, 50, 2, 60),
    ]
    assert summary == expected
    print("Exact Magnus truncation degree:", MAX_DEGREE)
    print("Jacobi syzygy lifts tested:", len(summary))
    for a, b, i, support, max_coeff, l1 in summary:
        print(f"pair=({a},{b}), relator=R{i}: "
              f"degrees 1-5 vanish; degree-6 support={support}, "
              f"max_abs_coefficient={max_coeff}, l1={l1}")
    print("All six lifted words lie in the normal closure of the relators.")
    print("All six have initial degree six, not five.")
    print("This does not classify all filtered syzygies.")


if __name__ == "__main__":
    main()
