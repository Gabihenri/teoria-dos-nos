#!/usr/bin/env python3
"""Exact finite congruence checks for the cyclotomic Milnor square of Z[C7].

This script checks integer evaluations and residue classes. It does not
compute K_1(O), SK_1(O), or the Whitehead group.
"""
from math import gcd

def units_mod_7():
    return [a for a in range(7) if gcd(a, 7) == 1]

def main():
    phi_at_one = sum(1 for _ in range(7))
    assert phi_at_one == 7
    aug_23 = 2**3 - 7
    aug_36 = 3**6 - 104*7
    assert aug_23 == 1
    assert aug_36 == 1
    residue_23 = pow(2, 3, 7)
    residue_36 = pow(3, 6, 7)
    assert residue_23 == 1
    assert residue_36 == 1
    units = units_mod_7()
    assert len(units) == 6
    # F_7^* is cyclic of order 6; 3 is a generator.
    assert len({pow(3, k, 7) for k in range(6)}) == 6
    print("Phi_7(1)=7: PASS")
    print("Bass augmentations: u_(2,3)(1)=u_(3,6)(1)=1: PASS")
    print("Residual congruences modulo 7: PASS")
    print("F_7^* has six elements and 3 is a generator: PASS")
    print("No K_1(O), SK_1(O), or Wh(C7) index is computed.")

if __name__ == "__main__":
    main()
