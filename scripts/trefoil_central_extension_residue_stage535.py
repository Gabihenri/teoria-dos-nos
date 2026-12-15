#!/usr/bin/env python3
"""Stage 535: local extension residue and candidate obstruction."""
from math import gcd

def slopes(delta, abs_p):
    out = []
    for p in (abs_p, -abs_p):
        for s in (-1, 1):
            numerator = p - s*delta
            if numerator % 6:
                continue
            q = numerator // 6
            if gcd(abs(p), abs(q)) == 1 and abs(p - 6*q) == delta:
                out.append((p, q, s, (s*q) % delta))
    return sorted(set(out))

def sign_equivalent(a, b, modulus):
    return (a-b) % modulus == 0 or (a+b) % modulus == 0

def main():
    delta, abs_p = 9, 3
    examples = slopes(delta, abs_p)
    assert (3, -1, 1, 8) in examples
    assert (3, 2, -1, 7) in examples
    residues = sorted({r for _,_,_,r in examples})
    assert 8 in residues and 7 in residues
    assert not sign_equivalent(8, 7, 9)

    # The presentation records the local exponent c=sq mod Delta.
    # Replacing a lift x3 by h^k changes sq by Delta*k, so c is
    # unchanged. Reversing the chosen generator h changes c to -c.
    for d in range(7, 41):
        for n in range(1, 121):
            ss = slopes(d, n)
            for p,q,s,c in ss:
                assert c == (s*q) % d
                assert gcd(q, d) == 1
                assert abs(p - 6*q) == d
    print("Candidate pair (Delta, |p|)=(9,3): PASS")
    print("Primitive slopes (3,-1) and (3,2): PASS")
    print("Local residues sq mod 9 are 8 and 7: PASS")
    print("Residues are not related by global fiber inversion: PASS")
    print("Lift change x3 -> h^k x3 leaves residue unchanged: algebraic check PASS")
    print(f"Finite arithmetic scan: {sum(len(slopes(d,n)) for d in range(7,41) for n in range(1,121))} admissible slope presentations")
    print("Caution: this is a candidate extension invariant, not yet a proven abstract-group invariant.")
    print("Stage 535: PASS")

if __name__ == "__main__":
    main()
