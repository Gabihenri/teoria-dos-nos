#!/usr/bin/env python3
"""Exact Hilbert/PBW audit for the rational lower-central ranks of Borromean rings.

The theoretical input is the mild 3-generator, 2-relator presentation
described by Suciu--Wang, Example 7.7. This script verifies the combinatorial
Anick leading-word test for a Jacobi-equivalent relator basis and computes
the Hilbert/PBW coefficients through degree nine using Fraction arithmetic.
It does not compute integral torsion.
"""
from fractions import Fraction


def mobius(n):
    x, primes, d = n, 0, 2
    while d * d <= x:
        if x % d == 0:
            x //= d
            primes += 1
            if x % d == 0:
                return 0
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        primes += 1
    return -1 if primes % 2 else 1


def has_proper_overlap(a, b):
    return any(a[-k:] == b[:k] for k in range(1, min(len(a), len(b))))


def verify_anick_words():
    # Lexicographic order x > y > z.
    # rho_1=[x,[y,z]] has leading word xyz.
    # sigma_2=[y,[z,x]] has leading word xzy.
    words = ("xyz", "xzy")
    assert len(set(words)) == 2
    for i, a in enumerate(words):
        for j, b in enumerate(words):
            assert not (a in b or b in a) if i != j else True
            assert not has_proper_overlap(a, b)
    return words


def hilbert_and_pbw(max_degree=9):
    # H(t)=1/(1-3t+2t^3), so h_n=3h_(n-1)-2h_(n-3).
    h = [Fraction(0) for _ in range(max_degree + 1)]
    h[0] = Fraction(1)
    for n in range(1, max_degree + 1):
        h[n] = 3 * h[n - 1] - (2 * h[n - 3] if n >= 3 else 0)

    # If log H(t)=sum l_n t^n, then H'=H*(log H)'.
    # Set c_n=n*l_n=n*[t^n]log H.
    c = [Fraction(0) for _ in range(max_degree + 1)]
    for n in range(1, max_degree + 1):
        c[n] = n * h[n] - sum(k * c[k] * h[n-k] / k
                               for k in range(1, n))
        c[n] /= n

    # PBW: c_n=sum_{d|n} d*phi_d. Möbius inversion gives phi_n.
    phi = {}
    for n in range(1, max_degree + 1):
        phi[n] = sum(mobius(n // d) * c[d]
                     for d in range(1, n + 1) if n % d == 0) / n
        assert phi[n].denominator == 1
    return h, c, {n: int(phi[n]) for n in phi}


def main():
    leading = verify_anick_words()
    h, c, phi = hilbert_and_pbw(9)
    expected = {1: 3, 2: 3, 3: 6, 4: 12, 5: 30,
                6: 65, 7: 162, 8: 381, 9: 940}
    assert phi == expected
    print("Anick leading words:", leading)
    print("Hilbert coefficients h_0..h_9:", [int(x) for x in h])
    print("c_n = n*[t^n]log H:", [int(x) for x in c[1:]])
    print("Rational lower-central ranks phi_n:", phi)
    print("Rank of degree-nine free-Lie ideal:", 2184 - phi[9], "= 1244")
    print("Integral torsion: not addressed by this calculation.")


if __name__ == "__main__":
    main()
