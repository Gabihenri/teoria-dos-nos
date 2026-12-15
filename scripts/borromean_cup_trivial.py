#!/usr/bin/env python3
"""Audit elementary data behind the trivial-coefficient cup-product result.

The topological theorem identifying the degree-one cup pairing with pairwise
linking data is stated in the research note; this script does not prove it.
"""
from itertools import product

GENERATORS = "abc"


def reduce_word(word):
    out = []
    for ch in word:
        if out and out[-1] == ch.swapcase():
            out.pop()
        else:
            out.append(ch)
    return tuple(out)


def multiply(*words):
    return reduce_word(tuple(ch for word in words for ch in word))


def inverse(word):
    return tuple(ch.swapcase() for ch in reversed(word))


def commutator(u, v):
    return multiply(u, v, inverse(u), inverse(v))


def exponent_sums(word):
    result = {g: 0 for g in GENERATORS}
    for ch in word:
        result[ch.lower()] += 1 if ch.islower() else -1
    return result


def main():
    a, b, c = ("a",), ("b",), ("c",)
    relator_1 = commutator(a, commutator(c, ("B",)))
    relator_2 = commutator(b, commutator(a, ("C",)))
    assert exponent_sums(relator_1) == {"a": 0, "b": 0, "c": 0}
    assert exponent_sums(relator_2) == {"a": 0, "b": 0, "c": 0}

    # The presentation spine has one 0-cell, three 1-cells, two 2-cells.
    cell_counts = (1, 3, 2)
    euler_characteristic = cell_counts[0] - cell_counts[1] + cell_counts[2]
    assert euler_characteristic == 0

    # Pairwise linking matrix of the Borromean rings.
    linking = (
        (0, 0, 0),
        (0, 0, 0),
        (0, 0, 0),
    )
    assert all(linking[i][j] == 0
               for i, j in product(range(3), repeat=2))

    # With the standard link-exterior cup/linking pairing, all degree-one
    # products vanish. This is a theorem-based input, not a Fox computation.
    cup_matrix = tuple(tuple(0 for _ in range(3)) for _ in range(3))
    assert cup_matrix == linking

    print("Both relators have zero exponent sums: PASS")
    print("Presentation spine cell counts (1,3,2), Euler characteristic 0: PASS")
    print("Borromean pairwise linking matrix is zero: PASS")
    print("Trivial-coefficient degree-one cup pairing is zero: PASS")
    print("Note: local-coefficient cup products are NOT computed here.")


if __name__ == "__main__":
    main()
