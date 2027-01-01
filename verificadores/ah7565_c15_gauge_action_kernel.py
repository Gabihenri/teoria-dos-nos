#!/usr/bin/env python3
"""AH.7.565-C15: exact kernels and orbit-stabilizers of the finite lift-change action."""
import importlib.util
from itertools import product
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "ah7531", Path("verificadores/ah7531_c15_full_class2_relation_audit.py")
)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
base = audit.base
ZERO_PARAMS = (0,) * 11


def matvec_f2(A, u):
    return tuple(sum(A[i][j] * u[j] for j in range(4)) % 2 for i in range(len(A)))


def gauge_delta(H, a, u):
    # b' = b + (I + H^T)u and q' = q + a^T u, over F_2.
    return tuple(
        (u[j] + sum(H[i][j] * u[i] for i in range(4))) % 2
        for j in range(4)
    ) + (sum(a[i] * u[i] for i in range(4)) % 2,)


def transform(params, H, a, u):
    c, b, q = params[:6], params[6:10], params[10]
    delta = gauge_delta(H, a, u)
    return tuple(c) + tuple((b[j] + delta[j]) % 2 for j in range(4)) + ((q + delta[4]) % 2,)


def rank_f2(rows, ncols=4):
    A = [[x % 2 for x in row] for row in rows]
    r = 0
    for j in range(ncols):
        pivot = next((i for i in range(r, len(A)) if A[i][j]), None)
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        for i in range(len(A)):
            if i != r and A[i][j]:
                A[i] = [x ^ y for x, y in zip(A[i], A[r])]
        r += 1
    return r


def kernel_vectors(H, a):
    rows = []
    for j in range(4):
        rows.append(tuple(((1 if i == j else 0) + H[i][j]) % 2 for i in range(4)))
    rows.append(tuple(x % 2 for x in a))
    return {u for u in product((0, 1), repeat=4) if all(x == 0 for x in matvec_f2(rows, u))}, rows


def main():
    expected = {
        "M1": {"rank": 1, "kernel_size": 8, "orbit_size": 2, "orbits": 64,
               "kernel_basis": {(1,0,0,0), (0,1,0,0), (0,0,0,1)}},
        "M2": {"rank": 2, "kernel_size": 4, "orbit_size": 4, "orbits": 16,
               "kernel_basis": {(1,0,0,0), (0,0,0,1)}},
        "M3": {"rank": 2, "kernel_size": 4, "orbit_size": 4, "orbits": 16,
               "kernel_basis": {(1,0,0,0), (0,0,0,1)}},
    }
    kernels = {}
    for name, model in base.MODELS.items():
        H, a = model["H"], model["a"]
        K, rows = kernel_vectors(H, a)
        image_rank = rank_f2(rows)
        exp = expected[name]
        assert len(K) == exp["kernel_size"]
        assert image_rank == exp["rank"]
        # The displayed basis is checked by enumerating its span, not merely by rank.
        basis = exp["kernel_basis"]
        span = {tuple(sum(bit * v[j] for bit, v in zip(coeff, basis)) % 2
                      for j in range(4))
                for coeff in product((0, 1), repeat=len(basis))}
        assert span == K
        kernels[name] = K

        survivors = {
            p for p in product((0, 1), repeat=11)
            if audit.valid(H, a, p)
        }
        unseen = set(survivors)
        orbit_sizes = []
        while unseen:
            p = min(unseen)
            orbit = {transform(p, H, a, u) for u in product((0, 1), repeat=4)}
            assert orbit <= survivors
            assert len(orbit) == exp["orbit_size"]
            # The point stabilizer is the same kernel for every parameter tuple.
            fixed = {u for u in product((0, 1), repeat=4) if transform(p, H, a, u) == p}
            assert fixed == K
            unseen -= orbit
            orbit_sizes.append(len(orbit))
        assert len(orbit_sizes) == exp["orbits"]
        assert len(survivors) == exp["orbits"] * exp["orbit_size"]
        print(f"{name}: rank(delta)={image_rank}, |ker(delta)|={len(K)}, "
              f"orbit size={exp['orbit_size']}, survivors={len(survivors)}, "
              f"orbits={len(orbit_sizes)}")
        print(f"{name}: kernel vectors={sorted(K)}")

    assert kernels["M2"] == kernels["M3"]
    print("PASS: exact F2 gauge kernels, point stabilizers, and orbit-stabilizer counts.")
    print("Scope: the implemented finite class-two presentation ansatz only; not H^2 or Wh(C15).")


if __name__ == "__main__":
    main()
