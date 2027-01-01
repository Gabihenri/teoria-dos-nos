#!/usr/bin/env python3
"""AH.7.571-C15: abstract classification of the 2-primary torsion linking pairing."""
import importlib.util
from itertools import product
from pathlib import Path


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, Path(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


struct = load("ah7503", "verificadores/ah7503_c15_h1_h2_structural_constraints.py")
uct = load("ah7526", "verificadores/ah7526_c15_cohomology_uct_bockstein_exact_sequence.py")


def mat_vec(A, x):
    return tuple(sum(A[i][j] * x[j] for j in range(len(x))) % 2
                 for i in range(len(A)))


def rank_f2(A):
    if not A:
        return 0
    M = [[x % 2 for x in row] for row in A]
    r = 0
    for j in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][j]), None)
                 if r < len(M) else None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][j]:
                M[i] = [x ^ y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def all_matrices(r):
    return tuple(
        tuple(tuple((mask >> (i*r+j)) & 1 for j in range(r)) for i in range(r))
              for mask in range(1 << (r*r))
    )


def main():
    expected_torsion = {"M1": 2, "M2": 1, "M3": 1}
    for name, data in struct.MODELS.items():
        r = expected_torsion[name]
        assert len(data["tor_H2"]) == r and len(data["tor_H3"]) == r
        assert all(n == 2 for n in data["tor_H2"] + data["tor_H3"])
        assert uct.DATA[name]["tor_h2"] == r
        assert uct.DATA[name]["tor_h1"] == r
        assert uct.DATA[name]["bockstein_rank"] == r

        # Poincare duality gives a perfect linking pairing
        # Tor H^2 x Tor H^3 -> Q/Z. Both groups have exponent two,
        # so its values are 0 or 1/2 and 2*lambda is a nonsingular
        # bilinear form over F2.
        matrices = all_matrices(r)
        nonsingular = [A for A in matrices if rank_f2(A) == r]
        expected_gl = 1 if r == 1 else 6
        assert len(nonsingular) == expected_gl
        for A in nonsingular:
            # Independent change of basis in the second factor normalizes A:
            # P=A^{-1}, hence P A=I over F2.
            # Find the inverse by exhaustive search (r <= 2).
            inverse = next(
                P for P in matrices
                if all(mat_vec(P, tuple(A[i][j] for i in range(r)))[k]
                       == int(k == j)
                       for j in range(r) for k in range(r))
            )
            product = tuple(
                tuple(sum(inverse[i][k] * A[k][j] for k in range(r)) % 2
                      for j in range(r))
                for i in range(r)
            )
            assert product == tuple(tuple(int(i == j) for j in range(r))
                                    for i in range(r))

        print(f"{name}: Tor H2 = Tor H3 = (Z/2)^{r}; linking rank={r}.")
        print(f"{name}: nonsingular F2 pairing matrices={len(nonsingular)}; "
              "all normalize to the identity under independent basis changes.")
        if name == "M1":
            print("M1: Tor H2 generators are represented after reduction by [b0],[b1].")
        else:
            print(f"{name}: Tor H2 generator is represented after reduction by [b3].")

    print("PASS: the abstract torsion linking pairing is the standard perfect pairing")
    print("between (Z/2)^r and its dual, with r=2,1,1.")
    print("The explicit geometric/cellular dual basis in Tor H3 is not constructed.")
    print("No identification with Whitehead torsion is claimed.")


if __name__ == "__main__":
    main()
