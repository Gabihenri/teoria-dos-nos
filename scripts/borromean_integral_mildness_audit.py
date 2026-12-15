#!/usr/bin/env python3
"""Integral audit for the Borromean mild presentation.

Checks the Anick combinatorial-freeness certificate in a characteristic-
independent way (unit leading coefficients and no proper overlaps), then
recomputes the PBW/LCS ranks through degree nine using exact Fractions.

The all-primes torsion argument is mathematical and is documented in
diario_de_pesquisa/etapa-211-criterio-integral-torsao-borromeanos-2026-12-15.md.
This script does not pretend to test infinitely many primes computationally.
"""
from fractions import Fraction
from itertools import product

ORDER = {"z": 0, "y": 1, "x": 2}


def lex_key(word):
    return tuple(ORDER[c] for c in word)


def mobius(n):
    x, prime_count, d = n, 0, 2
    while d * d <= x:
        if x % d == 0:
            x //= d
            prime_count += 1
            if x % d == 0:
                return 0
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        prime_count += 1
    return -1 if prime_count % 2 else 1


def proper_overlap(a, b):
    return any(a[-k:] == b[:k] for k in range(1, min(len(a), len(b))))


def verify_anick_certificate():
    # rho_1=[x,[y,z]], rho_2=[y,[z,x]]
    expansions = {
        "rho1": {"xyz": 1, "xzy": -1, "yzx": -1, "zyx": 1},
        "rho2": {"yzx": 1, "yxz": -1, "zxy": -1, "xzy": 1},
    }
    leaders = {"rho1": "xyz", "rho2": "xzy"}
    for name, poly in expansions.items():
        assert len(poly) == 4
        assert all(c in (-1, 1) for c in poly.values())
        leader = leaders[name]
        assert abs(poly[leader]) == 1
        assert all(lex_key(w) <= lex_key(leader) for w in poly)
    words = tuple(leaders.values())
    assert len(set(words)) == 2
    for a, b in product(words, repeat=2):
        assert not proper_overlap(a, b)
    for i, a in enumerate(words):
        for j, b in enumerate(words):
            if i != j:
                assert a not in b and b not in a
    return leaders


def hilbert_pbw(max_degree=9):
    # H(t)=1/(1-3t+2t^3).
    h = [Fraction(0) for _ in range(max_degree + 1)]
    h[0] = Fraction(1)
    for n in range(1, max_degree + 1):
        h[n] = 3 * h[n - 1] - (2 * h[n - 3] if n >= 3 else 0)

    # c_n = n*[t^n]log(H), using H'=H*(log H)'.
    c = [Fraction(0) for _ in range(max_degree + 1)]
    for n in range(1, max_degree + 1):
        c[n] = n * h[n] - sum(c[k] * h[n-k] for k in range(1, n))

    # PBW: c_n = sum_{d|n} d*phi_d.
    phi = {}
    for n in range(1, max_degree + 1):
        value = sum(mobius(n // d) * c[d]
                    for d in range(1, n + 1) if n % d == 0) / n
        assert value.denominator == 1
        phi[n] = int(value)
    return h, c, phi


def main():
    leaders = verify_anick_certificate()
    h, c, phi = hilbert_pbw(9)
    expected = {1: 3, 2: 3, 3: 6, 4: 12, 5: 30,
                6: 65, 7: 162, 8: 381, 9: 940}
    assert phi == expected
    print("Integral unit-leading Anick certificate: PASS")
    print("Leading words:", leaders)
    print("Hilbert coefficients:", [int(v) for v in h])
    print("c_n:", [int(v) for v in c[1:]])
    print("LCS ranks:", phi)
    print("Weight-nine integral layer: Z^940 (by the all-primes proof).")
    print("No finite-prime sampling is used as a substitute for the proof.")


if __name__ == "__main__":
    main()
