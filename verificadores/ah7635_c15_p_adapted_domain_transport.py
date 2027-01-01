#!/usr/bin/env python3
"""AH.7.635-C15: exact transport of M2 finite segments to the P-adapted domain."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
models = runpy.run_path(str(ROOT / "verificadores/ah7529_c15_class2_central_lift_constraints.py"))["MODELS"]
local = runpy.run_path(str(ROOT / "verificadores/ah7626_c15_local_quotient_germ_reconstruction.py"))
edges_fn, torus, sub = local["edges_fn"], local["torus"], local["sub"]
grouped_germs, pair_signature = local["grouped_germs"], local["pair_signature"]

P = [
    [Q(1), Q(0), Q(0), Q(1)],
    [Q(-3), Q(1), Q(-2), Q(0)],
    [Q(-3), Q(0), Q(-1), Q(-2)],
    [Q(0), Q(0), Q(0), Q(1)],
]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def matvec(A, v):
    return tuple(sum(A[i][j] * v[j] for j in range(4)) for i in range(4))


def inverse(A):
    M = [A[i][:] + [Q(int(i == j)) for j in range(4)] for i in range(4)]
    for c in range(4):
        pivot = next(r for r in range(c, 4) if M[r][c])
        M[c], M[pivot] = M[pivot], M[c]
        p = M[c][c]
        M[c] = [x / p for x in M[c]]
        for r in range(4):
            if r != c:
                f = M[r][c]
                M[r] = [M[r][j] - f * M[c][j] for j in range(8)]
    return [row[4:] for row in M]


def det(A):
    M = [row[:] for row in A]
    out = Q(1)
    for c in range(4):
        pivot = next((r for r in range(c, 4) if M[r][c]), None)
        if pivot is None:
            return Q(0)
        if pivot != c:
            M[c], M[pivot] = M[pivot], M[c]
            out = -out
        p = M[c][c]
        out *= p
        for r in range(c + 1, 4):
            f = M[r][c] / p
            for j in range(c + 1, 4):
                M[r][j] -= f * M[c][j]
    return out


def endpoint_records(H):
    rows = []
    for edge, (p, q) in enumerate(edges_fn(H)):
        direction = sub(q, p)
        rows.append((edge, 0, torus(p), direction))
        rows.append((edge, 1, torus(q), tuple(-x for x in direction)))
    return rows


def main():
    H2 = [[Q(x) for x in row] for row in models["M2"]["H"]]
    H3 = [[Q(x) for x in row] for row in models["M3"]["H"]]
    a2 = tuple(Q(x) for x in models["M2"]["a"])
    a3 = tuple(Q(x) for x in models["M3"]["a"])
    Pinv = inverse(P)

    assert det(P) == -1
    assert matmul(P, Pinv) == [[Q(int(i == j)) for j in range(4)] for i in range(4)]
    assert matmul(P, H2) == matmul(H3, P)
    assert matvec(P, a2) == a3

    source = endpoint_records(models["M2"]["H"])
    transported = []
    for edge, slot, vertex, direction in source:
        lifted = matvec(P, vertex)
        recovered = matvec(Pinv, lifted)
        assert recovered == vertex
        assert all(Q(0) <= x <= Q(1) for x in recovered), ("outside P-adapted domain", edge, slot)
        transported.append((edge, slot, torus(lifted), matvec(P, direction)))

    source_counts, source_local = pair_signature(grouped_germs(source))
    image_counts, image_local = pair_signature(grouped_germs(transported))
    assert source_counts == image_counts
    assert len(source_local) == len(image_local)
    assert set(image_local) == {torus(matvec(P, v)) for v in source_local}

    # Exact coordinate bounds of P([0,1]^4), obtained from row-wise extrema.
    bounds = []
    for row in P:
        bounds.append((sum(min(Q(0), x) for x in row), sum(max(Q(0), x) for x in row)))
    print("P determinant = -1; P and P^-1 are exact integer matrices.")
    print("P H_M2 = H_M3 P and P a_M2 = a_M3: PASS.")
    print(f"Coordinate bounds of P([0,1]^4): {bounds}.")
    print(f"Transported finite segments: {len(edges_fn(models['M2']['H']))}; endpoint germs: {len(source)}.")
    print(f"Pair-type counts preserved exactly: {dict(sorted(source_counts.items()))}.")
    print(f"Quotient vertex classes transported bijectively: {len(source_local)}.")
    print("PASS: the M2 finite segment family and its germ data are exactly transported into the P-adapted parallelepiped.")
    print("Limit: this is not an independent enumeration of all M3 segments clipped to P([0,1]^4); it does not establish equality with the standard-cube M3 enumeration or global topological equivalence.")


if __name__ == "__main__":
    main()
