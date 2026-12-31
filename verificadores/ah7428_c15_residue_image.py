#!/usr/bin/env python3
"""Exact residue-field checks for the C15 Milnor-square image (AH.7.428)."""

def trim(a):
    a = [v % 3 for v in a]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a

def add3(a, b):
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
                 for i in range(max(len(a), len(b)))])

def mul3(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i + j] = (c[i + j] + u * v) % 3
    for k in range(len(c) - 1, 3, -1):
        v = c[k] % 3
        for j in range(4):
            c[k - 4 + j] = (c[k - 4 + j] - v) % 3
    return trim(c[:4])

def pow3(a, n):
    r = [1]
    while n:
        if n & 1:
            r = mul3(r, a)
        a = mul3(a, a)
        n //= 2
    return r

def order3(a):
    z = [1]
    for n in range(1, 81):
        z = mul3(z, a)
        if z == [1]:
            return n
    raise AssertionError("order does not divide 80")

def exp_in_y(v, y, n=40):
    for k in range(n):
        if pow3(y, k) == v:
            return k
    return None

x = [0, 1]
y = add3([1], x)
lam = add3([1], [(-v) % 3 for v in x])
assert order3(x) == 5 and order3(y) == 40 and order3(lam) == 80
assert pow3(y, 32) == x
assert pow3(lam, 4) == pow3(y, 34)

ratio_exponents = {}
for a in range(1, 5):
    numerator = add3([1], [(-v) % 3 for v in pow3(x, a)])
    ratio = mul3(numerator, pow3(lam, 79))
    e = exp_in_y(ratio, y)
    assert e is not None
    ratio_exponents[a] = e
assert ratio_exponents == {1: 0, 2: 1, 3: 37, 4: 28}

phi = add3(add3([1], x), pow3(x, 4))
assert exp_in_y(phi, y) == 5

def add5(a, b):
    return ((a[0] + b[0]) % 5, (a[1] + b[1]) % 5)

def mul5(a, b):
    return ((a[0]*b[0] - a[1]*b[1]) % 5,
            (a[0]*b[1] + a[1]*b[0] - a[1]*b[1]) % 5)

def pow5(a, n):
    r = (1, 0)
    while n:
        if n & 1:
            r = mul5(r, a)
        a = mul5(a, a)
        n //= 2
    return r

def order5(a):
    z = (1, 0)
    for n in range(1, 25):
        z = mul5(z, a)
        if z == (1, 0):
            return n
    raise AssertionError("order does not divide 24")

s = (0, 1)
g = add5((1, 0), (0, 4))  # 1-s in F25
assert order5(s) == 3 and order5(g) == 24
assert pow5(g, 6) == (3, 0)
assert {pow5(g, 6*k) for k in range(4)} == {(1,0),(3,0),(4,0),(2,0)}
mu6 = {pow5(g, 4*k) for k in range(6)}
assert len(mu6) == 6

print("F81: ord(x)=5, ord(y)=40, ord(1-x)=80")
print("F81: y^32=x; (1-x)^4=y^34")
print("F81: (1-x^a)/(1-x) exponents:", ratio_exponents)
print("F81: phi=1+x+x^-1=y^5")
print("F25: ord(s)=3, ord(1-s)=24")
print("F25: F5*=<(1-s)^6>, mu6=<(1-s)^4>")
print("Compatibility e+6m+4n=0 mod 4 forces e even.")
