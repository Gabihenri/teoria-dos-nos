#!/usr/bin/env python3
"""Exact modular checks for homotopy and simple-homotopy lens criteria.

For 3D lens spaces L(p,q), L(p,q'):
  homotopy equivalence iff q*q' = +/- m^2 (mod p) for some unit m;
  simple homotopy equivalence iff q' = +/-q or +/-q^{-1} (mod p).
The script checks congruences only; it does not construct maps or compute
Whitehead torsion in Wh(C_p).
"""
from math import gcd
import argparse

def units(p):
    return [a for a in range(1, p) if gcd(a, p) == 1]

def homotopy_equivalent(p, q, qp):
    if p < 2 or gcd(p, q) != 1 or gcd(p, qp) != 1:
        raise ValueError("Require p >= 2 and q,q' units modulo p")
    return any((q * qp - sign * m * m) % p == 0
               for m in units(p) for sign in (1, -1))

def simple_homotopy_equivalent(p, q, qp):
    if p < 2 or gcd(p, q) != 1 or gcd(p, qp) != 1:
        raise ValueError("Require p >= 2 and q,q' units modulo p")
    inv = pow(q, -1, p)
    allowed = {(sign * value) % p
               for value in (q % p, inv) for sign in (1, -1)}
    return qp % p in allowed

def self_test():
    assert homotopy_equivalent(7, 1, 2)
    assert not simple_homotopy_equivalent(7, 1, 2)
    assert simple_homotopy_equivalent(7, 2, 4)
    assert homotopy_equivalent(5, 1, 4)
    print("OK: L(7,1)~L(7,2), not simple; L(7,2)~s L(7,4)")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--p", type=int)
    parser.add_argument("--q", type=int)
    parser.add_argument("--q-prime", type=int)
    args = parser.parse_args()
    if args.self_test:
        self_test()
    elif None not in (args.p, args.q, args.q_prime):
        print("Homotopy equivalent:",
              homotopy_equivalent(args.p, args.q, args.q_prime))
        print("Simple homotopy equivalent:",
              simple_homotopy_equivalent(args.p, args.q, args.q_prime))
    else:
        parser.error("Use --self-test or --p P --q Q --q-prime Q2")
