#!/usr/bin/env python3
"""Preliminary exact audit of the free Lie degree-five dimension on 3 letters."""
from itertools import product


def is_lyndon(word):
    return all(word < word[i:] + word[:i] for i in range(1, len(word)))


def mobius(n):
    factors = 0
    p = 2
    value = n
    while p * p <= value:
        if value % p == 0:
            value //= p
            factors += 1
            if value % p == 0:
                return 0
            while value % p == 0:
                value //= p
        p += 1
    if value > 1:
        factors += 1
    return -1 if factors % 2 else 1


def witt_rank(rank, degree):
    total = sum(
        mobius(d) * rank ** (degree // d)
        for d in range(1, degree + 1)
        if degree % d == 0
    )
    assert total % degree == 0
    return total // degree


def main():
    words = [
        word for word in product((1, 2, 3), repeat=5)
        if is_lyndon(word)
    ]
    assert len(words) == 48
    assert witt_rank(3, 5) == 48
    assert len(set(words)) == 48
    for word in words:
        for shift in range(1, len(word)):
            rotation = word[shift:] + word[:shift]
            assert word < rotation

    print("Witt rank L_5(3):", witt_rank(3, 5))
    print("Number of Lyndon words of length five:", len(words))
    print("Lyndon words:")
    for start in range(0, len(words), 6):
        print(" ".join("".join(map(str, w)) for w in words[start:start + 6]))
    print("Scope: free Lie dimension only; G5/G6 remains undetermined.")


if __name__ == "__main__":
    main()
