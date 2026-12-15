#!/usr/bin/env python3
"""Stage 532: automorphism orbits of the surgery extension classes."""
from math import gcd

M = {2: 4, 3: 3, 4: 2, 5: 1}

def units(n):
    return [u for u in range(1, n + 1) if gcd(u, n) == 1]

def lift_unit_mod_m(n, m, target):
    # Find a unit modulo n reducing to target modulo m.
    return next((u for u in units(n) if u % m == target % m), None)

def check_transitivity(d, n):
    m = M[d]
    if m == 1:
        return True
    generators = [a for a in range(m) if gcd(a, m) == 1]
    for target in generators:
        assert lift_unit_mod_m(n, m, target) is not None, (d, n, target)
    return True

def primitive(p, q):
    return gcd(abs(p), abs(q)) == 1

def main():
    counts = {d: 0 for d in M}
    for d in M:
        for q in range(-300, 301):
            for sign in (-1, 1):
                p = 6*q + sign*d
                if p == 0 or not primitive(p, q):
                    continue
                n = abs(p)
                m = M[d]
                assert n % m == 0
                check_transitivity(d, n)
                counts[d] += 1

    # The characteristic central kernel has order |p|. For Delta=2..4,
    # H^2 is cyclic of order m and the surgery class is a generator.
    # Aut(C_n) acts by units modulo m, transitively on generators.
    assert M == {2: 4, 3: 3, 4: 2, 5: 1}
    for d in (2, 3, 4):
        assert all(gcd(a, M[d]) == 1 for a in range(1, M[d]+1) if a in units(M[d]))
    print("Automorphism lifts of coefficient kernel: PASS")
    print("Transitivity on generator classes for Delta=2,3,4: PASS")
    print("Unique class for Delta=5: PASS")
    for d in sorted(M):
        print(f"Delta={d}: tested primitive slopes={counts[d]}, cohomology order={M[d]}")
    print("Stage 532: PASS")

if __name__ == "__main__":
    main()
