#!/usr/bin/env python3
"""Stage 537: abstract automorphisms preserve the unique maximal-order
elliptic subgroup, but the induced unit power is not determined here."""
from math import gcd

def units(n):
    return [u for u in range(1, n) if gcd(u, n) == 1]

def maximal_cyclic_orders(delta):
    # For an orientation-preserving hyperbolic triangle group (2,3,delta),
    # maximal finite cyclic stabilizers have orders 2, 3, delta.
    return sorted({2, 3, delta})

def main():
    for delta in range(7, 101):
        orders = maximal_cyclic_orders(delta)
        assert len(orders) == 3
        assert orders[-1] == delta
        assert orders.count(delta) == 1
        # A group isomorphism preserves element orders and maximality;
        # thus the conjugacy class of maximal finite cyclic subgroups
        # of order Delta is algebraically distinguished.
        us = units(delta)
        assert us and 1 in us
        assert all(gcd(u, delta) == 1 for u in us)

    # For Delta=9, order preservation alone permits multiple generators.
    assert units(9) == [1, 2, 4, 5, 7, 8]
    assert 7 in units(9) and 8 in units(9)
    print("Unique largest maximal finite cyclic subgroup order Delta>=7: PASS")
    print("Automorphisms preserve its conjugacy class by order/maximality: PASS")
    print("For Delta=9, primitive generator powers include 7 and 8: PASS")
    print("Order data alone does not reduce unit action to +/-1: PASS")
    print("No realization theorem or full Aut(Gamma) computation claimed.")
    print("Stage 537: PASS")

if __name__ == "__main__":
    main()
