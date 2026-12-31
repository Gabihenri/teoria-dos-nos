#!/usr/bin/env python3
"""Character evaluations and logarithmic diagnostics for Bass units of C7.

Exact polynomial coefficients are checked in Z[t]/(t^7-1).
Complex absolute values and logarithms are numerical diagnostics only;
they do not prove integral independence or compute Whitehead torsion.
"""
import cmath
import math

N = 7

def cyclic_mul(a, b):
    out = [0] * N
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[(i + j) % N] += x * y
    return out

def cyclic_pow(a, exponent):
    out = [1] + [0] * (N - 1)
    base = list(a)
    while exponent:
        if exponent & 1:
            out = cyclic_mul(out, base)
        base = cyclic_mul(base, base)
        exponent >>= 1
    return out

def bass_unit(k, m):
    if math.gcd(k, N) != 1 or pow(k, m, N) != 1:
        raise ValueError("Require k^m == 1 mod 7 and gcd(k,7)=1")
    c = (1 - k**m) // N
    s = [int(j < k) for j in range(N)]
    return [x + c for x in cyclic_pow(s, m)]

def evaluate(coeffs, j):
    z = cmath.exp(2j * math.pi * j / N)
    return sum(a * z**i for i, a in enumerate(coeffs))

def self_test():
    u23 = bass_unit(2, 3)
    u36 = bass_unit(3, 6)
    assert u23 == [0, 2, 2, 0, -1, -1, -1]
    assert u36 == [23, -8, -33, -33, -8, 23, 37]
    zeta = cmath.exp(2j * math.pi / N)
    for j in range(1, N):
        lhs23 = evaluate(u23, j)
        rhs23 = (1 + zeta**j)**3
        lhs36 = evaluate(u36, j)
        rhs36 = (1 + zeta**j + zeta**(2*j))**6
        assert abs(lhs23 - rhs23) < 1e-8
        assert abs(lhs36 - rhs36) < 1e-7
    print("j | |rho_j(u2,3)| | log |rho_j(u2,3)| |"
          " |rho_j(u3,6)| | log |rho_j(u3,6)|")
    for j in (1, 2, 3):
        a, b = abs(evaluate(u23, j)), abs(evaluate(u36, j))
        print(f"{j} | {a:.9f} | {math.log(a):.9f} |"
              f" {b:.9f} | {math.log(b):.9f}")
    print("log-sum u2,3:", sum(math.log(abs(evaluate(u23, j)))
                              for j in (1, 2, 3)))
    print("log-sum u3,6:", sum(math.log(abs(evaluate(u36, j)))
                              for j in (1, 2, 3)))
    print("Character identities checked numerically; no integral basis proven.")

if __name__ == "__main__":
    self_test()
