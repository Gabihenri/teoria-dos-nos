#!/usr/bin/env python3
"""Exact arithmetic checks for Bass units and Wh(C_7) rank.

This script does not compute K_1(Z[C_7]), prove a Bass unit theorem,
find an integral basis, or calculate the torsion of a particular map.
"""
from math import gcd

def euler_phi(n):
    if n < 1:
        raise ValueError("n must be positive")
    return sum(gcd(k, n) == 1 for k in range(1, n + 1))

def whitehead_rank_cyclic(n):
    if n <= 2:
        return 0
    if n % 2 == 0:
        # Rank formula for finite cyclic groups: r_Q - r_R.
        # For C_n this equals phi(n)/2 - 1 for n > 2.
        return euler_phi(n) // 2 - 1
    return euler_phi(n) // 2 - 1

def poly_mul_cyclic(a, b, n=7):
    out = [0] * n
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[(i + j) % n] += x * y
    return out

def poly_pow_cyclic(a, exponent, n=7):
    result = [1] + [0] * (n - 1)
    base = list(a)
    while exponent:
        if exponent & 1:
            result = poly_mul_cyclic(result, base, n)
        base = poly_mul_cyclic(base, base, n)
        exponent >>= 1
    return result

def bass_unit(k, m, n=7):
    if gcd(k, n) != 1 or (pow(k, m, n) - 1) % n:
        raise ValueError("Require gcd(k,n)=1 and k^m == 1 mod n")
    c = (1 - k**m) // n
    s = [1 if j < k else 0 for j in range(n)]
    power = poly_pow_cyclic(s, m, n)
    return [power[j] + c for j in range(n)]

def self_test():
    assert euler_phi(7) == 6
    assert whitehead_rank_cyclic(7) == 2
    u23 = bass_unit(2, 3)
    assert u23 == [0, 2, 2, 0, -1, -1, -1]
    assert sum(u23) == 1
    u36 = bass_unit(3, 6)
    assert sum(u36) == 1
    assert pow(2, 3, 7) == 1 and pow(3, 6, 7) == 1
    print("Wh(C7) rank from theorem:", whitehead_rank_cyclic(7))
    print("u_(2,3) coefficients:", u23)
    print("u_(3,6) coefficients:", u36)
    print("Checks passed; no Whitehead torsion of a map was computed.")

if __name__ == "__main__":
    self_test()
