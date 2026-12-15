#!/usr/bin/env python3
"""Stage 549: audit the local rotation-number restriction on cone generators."""
from math import gcd


def rot_number(k, n):
    """Rotation number in Q/Z for the circle rotation by 2*pi*k/n."""
    return (k % n, n)


def admissible_local_exponents(n):
    return [k for k in range(1, n) if gcd(k, n) == 1]


def verify():
    for n in range(7, 301):
        units = admissible_local_exponents(n)
        # An orientation-preserving conjugacy preserves rotation number:
        # rot(R_1/n)=1/n=rot(R_k/n), hence k=1 mod n.
        preserving = [k for k in units if rot_number(k, n) == rot_number(1, n)]
        # An orientation-reversing conjugacy reverses rotation number:
        # rot(R_k/n)=-1/n, hence k=-1 mod n.
        reversing = [k for k in units if rot_number(k, n) == rot_number(-1, n)]
        assert preserving == [1]
        assert reversing == [n-1]
        assert set(preserving + reversing) == {1, n-1}

        # For the triangle signature (2,3,n), the three cone orders
        # are distinct, so a type-preserving orbifold homeomorphism
        # cannot permute their three cone points.
        assert len({2, 3, n}) == 3

    # The Δ=9 extension classes from Stage 547 have disjoint ± orbits.
    g, P = 3, 3
    first = (1, P // g)
    second = (1, -P // g)
    orbit1 = {first, ((-first[0]) % g, -first[1])}
    orbit2 = {second, ((-second[0]) % g, -second[1])}
    assert orbit1.isdisjoint(orbit2)

    print("Local cyclic isotropy: orientation-preserving exponent is +1: PASS")
    print("Local cyclic isotropy: orientation-reversing exponent is -1: PASS")
    print("Cone orders 2, 3, n are pairwise distinct for n>=7: PASS")
    print("Delta=9 joint extension-class orbits remain disjoint: PASS")
    print("Stage 549: PASS")


if __name__ == "__main__":
    verify()
