#!/usr/bin/env python3
"""Exact cyclotomic-ring checks for Reidemeister torsion of lens spaces.

Computes tau_n = (1-zeta**n)(1-zeta**(r*n)), q*r = 1 mod p,
in Z[zeta] = Z[x]/(Phi_p(x)). This checks examples; it is not a proof
of the general topological classification theorem.
"""
from math import gcd
import argparse

def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a

def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)

def div_exact(a, b):
    a, b = a[:], trim(b[:])
    if b[-1] != 1:
        raise ValueError("Expected monic divisor")
    q = [0] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(a):
        k, c = len(a) - len(b), a[-1]
        q[k] = c
        for j in range(len(b)):
            a[k + j] -= c * b[j]
        trim(a)
    if any(a):
        raise ArithmeticError("Polynomial division was not exact")
    return trim(q)

def divisors(n):
    return [d for d in range(1, n) if n % d == 0]

def cyclotomic(n):
    poly = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        poly = div_exact(poly, cyclotomic(d))
    return trim(poly)

def reduce_poly(poly, modulus):
    a = poly[:]
    while len(a) >= len(modulus):
        k, c = len(a) - len(modulus), a[-1]
        for j in range(len(modulus)):
            a[k + j] -= c * modulus[j]
        trim(a)
    return tuple(a + [0] * (len(modulus) - 1 - len(a)))

def one_minus_power(k):
    return [1] + [0] * (k - 1) + [-1]

def torsion_polynomial(p, q, n):
    if gcd(p, q) != 1 or gcd(p, n) != 1:
        raise ValueError("Require gcd(p,q)=gcd(p,n)=1")
    r = pow(q, -1, p)
    return reduce_poly(mul(one_minus_power(n),
                           one_minus_power((r * n) % p)), cyclotomic(p))

def multiply_x_power(poly, k, modulus):
    return reduce_poly([0] * k + list(poly), modulus)

def unit_orbit_canonical(poly, p):
    modulus = cyclotomic(p)
    candidates = []
    for k in range(p):
        shifted = multiply_x_power(poly, k, modulus)
        candidates.extend((shifted, tuple(-c for c in shifted)))
    return min(candidates)

def torsion_spectrum(p, q):
    if p < 2 or gcd(p, q) != 1:
        raise ValueError("Require p >= 2 and gcd(p,q)=1")
    return sorted(unit_orbit_canonical(torsion_polynomial(p, q, n), p)
                  for n in range(1, p) if gcd(n, p) == 1)

def self_test():
    assert cyclotomic(7) == [-1, -1, -1, -1, -1, -1, 1]
    assert pow(2, -1, 7) == 4
    assert torsion_spectrum(7, 1) != torsion_spectrum(7, 2)
    assert torsion_spectrum(7, 2) == torsion_spectrum(7, 4)
    print("OK: exact cyclotomic torsion checks for L(7,1), L(7,2), L(7,4)")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--p", type=int)
    parser.add_argument("--q", type=int)
    parser.add_argument("--compare", type=int)
    args = parser.parse_args()
    if args.self_test:
        self_test()
    elif args.p is not None and args.q is not None:
        spectrum = torsion_spectrum(args.p, args.q)
        print("Phi_p(x):", cyclotomic(args.p))
        print("Torsion spectrum modulo ±x^k:")
        for item in spectrum:
            print(item)
        if args.compare is not None:
            print("Spectra equal:", spectrum == torsion_spectrum(args.p, args.compare))
    else:
        parser.error("Use --self-test or --p P --q Q [--compare Q2]")
