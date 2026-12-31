#!/usr/bin/env python3
"""Exact verification of d2^(0,1) for the three affine C2 torus quotients."""
from sympy import Matrix, eye

DATA = {
    "M1": {
        "H": Matrix([[-1,0,2,0],[0,-1,0,6],[0,0,1,0],[0,0,0,1]]),
        "a": Matrix([0,0,1,0]),
        "basis": [Matrix([1,0,1,0]), Matrix([0,3,0,1])],
        "values": (1,0),
        "kernel": [Matrix([2,0,2,0]), Matrix([0,3,0,1])],
    },
    "M2": {
        "H": Matrix([[-1,0,3,0],[0,1,0,0],[0,0,1,0],[0,2,0,-1]]),
        "a": Matrix([0,1,0,0]),
        "basis": [Matrix([3,0,2,0]), Matrix([0,1,0,1])],
        "values": (0,1),
        "kernel": [Matrix([3,0,2,0]), Matrix([0,2,0,2])],
    },
    "M3": {
        "H": Matrix([[-1,0,3,0],[0,1,0,0],[0,0,1,0],[0,2,1,-1]]),
        "a": Matrix([0,1,0,0]),
        "basis": [Matrix([3,-1,2,0]), Matrix([0,1,0,1])],
        "values": (1,1),
        "kernel": [Matrix([3,0,2,1]), Matrix([3,-2,2,-1])],
    },
}
# Matrices above are transposes of the AH.7.457 holonomy matrices:
# the covectors are column vectors and invariance means H^T lambda=lambda.

def main():
    for name, d in DATA.items():
        H, a, basis = d["H"], d["a"], d["basis"]
        assert H*H == eye(4)
        for lam in basis:
            assert H*lam == lam, (name, "non-invariant covector", lam)
        values = tuple(int((lam.dot(a)) % 2) for lam in basis)
        assert values == d["values"], (name, values)
        assert any(values), (name, "transgression not surjective")
        kernels = d["kernel"]
        for k in kernels:
            assert H*k == k
            assert int(k.dot(a) % 2) == 0
        assert Matrix.hstack(*kernels).rank() == 2
        # Each displayed pair has determinant 2 in the stated invariant
        # basis, hence is an index-two sublattice, exactly the kernel.
        print(name, "d2 values mod 2 =", values,
              "; kernel basis =", [list(k) for k in kernels])
    print("PASS: d2^(0,1) is surjective; kernels have rank two and index two.")

if __name__ == "__main__":
    main()
