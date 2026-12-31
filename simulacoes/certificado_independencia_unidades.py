#!/usr/bin/env python3
"""Rational interval certificate for multiplicative independence in Q(zeta_7)^+.

All interval endpoints and the logarithm-series remainder are Fractions.
The test proves D = log(a1)log(a3)-log(a2)^2 is negative.
It proves independence, but not that alpha,beta form a fundamental basis.
"""
from fractions import Fraction as F

def poly_f(x):
    return x**3 + x**2 - 2*x - 1

def poly_g(x):
    return -x**3 + x**2 + 2*x - 1

def log_point_interval(x, terms=80):
    if x <= 0:
        raise ValueError("x must be positive")
    k, y = 0, x
    while y < 1:
        y *= 2
        k -= 1
    while y >= 2:
        y /= 2
        k += 1

    def bounds(v):
        z = (v - 1) / (v + 1)
        if z == 0:
            return F(0), F(0)
        total, power = F(0), z
        for j in range(terms):
            total += power / (2*j + 1)
            power *= z*z
        lower = 2 * total
        rem = 2 * power / ((2*terms + 1) * (1-z*z))
        return lower, lower + rem

    l2, u2 = bounds(F(2))
    ly, uy = bounds(y)
    if k >= 0:
        return ly + k*l2, uy + k*u2
    return ly + k*u2, uy + k*l2

def log_interval(lo, hi):
    if not (0 < lo < hi):
        raise ValueError("Need 0 < lo < hi")
    return log_point_interval(lo)[0], log_point_interval(hi)[1]

def interval_mul(a, b):
    v = (a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1])
    return min(v), max(v)

def interval_sub(a, b):
    return a[0]-b[1], a[1]-b[0]

def self_test():
    A1=(F(12469,10000), F(12470,10000))
    A2=(F(4450,10000), F(4451,10000))
    A3=(F(18019,10000), F(18020,10000))
    assert poly_f(A1[0]) < 0 < poly_f(A1[1])
    assert poly_g(A2[0]) > 0 > poly_g(A2[1])
    assert poly_g(A3[0]) < 0 < poly_g(A3[1])
    L1, L2, L3 = log_interval(*A1), log_interval(*A2), log_interval(*A3)
    D = interval_sub(interval_mul(L1,L3), interval_mul(L2,L2))
    assert D[1] < 0, "Interval did not certify a negative determinant"
    print("log(a1):", float(L1[0]), float(L1[1]))
    print("log(a2):", float(L2[0]), float(L2[1]))
    print("log(a3):", float(L3[0]), float(L3[1]))
    print("D:", float(D[0]), float(D[1]))
    print("CERTIFIED: D < 0; alpha,beta multiplicatively independent.")
    print("Finite index follows from Dirichlet; index 1 is not asserted.")

if __name__ == "__main__":
    self_test()
