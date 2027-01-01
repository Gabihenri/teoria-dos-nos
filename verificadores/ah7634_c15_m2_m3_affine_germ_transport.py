#!/usr/bin/env python3
"""AH.7.634-C15: audit whether the chosen cube enumeration is equivariant under M2-M3 conjugacy."""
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


def det4(A):
    M = [row[:] for row in A]
    det = Q(1)
    for c in range(4):
        pivot = next((r for r in range(c, 4) if M[r][c]), None)
        if pivot is None:
            return Q(0)
        if pivot != c:
            M[c], M[pivot] = M[pivot], M[c]
            det = -det
        p = M[c][c]
        det *= p
        for r in range(c + 1, 4):
            factor = M[r][c] / p
            for j in range(c + 1, 4):
                M[r][j] -= factor * M[c][j]
    return det


def endpoint_records(H):
    rows = []
    for edge, (p, q) in enumerate(edges_fn(H)):
        direction = sub(q, p)
        assert any(direction)
        rows.append((edge, 0, torus(p), direction))
        rows.append((edge, 1, torus(q), tuple(-x for x in direction)))
    return rows


def main():
    H2 = [[Q(x) for x in row] for row in models["M2"]["H"]]
    H3 = [[Q(x) for x in row] for row in models["M3"]["H"]]
    a2 = tuple(Q(x) for x in models["M2"]["a"])
    a3 = tuple(Q(x) for x in models["M3"]["a"])

    assert det4(P) == -1
    assert matmul(P, H2) == matmul(H3, P)
    assert matvec(P, a2) == a3

    rows2 = endpoint_records(models["M2"]["H"])
    rows3 = endpoint_records(models["M3"]["H"])
    transported = [
        (edge, slot, torus(matvec(P, vertex)), matvec(P, direction))
        for edge, slot, vertex, direction in rows2
    ]

    mapped_counts, mapped_local = pair_signature(grouped_germs(transported))
    target_counts, target_local = pair_signature(grouped_germs(rows3))
    assert mapped_counts != target_counts, "Expected raw cube-enumeration discrepancy was not reproduced."
    assert mapped_local != target_local, "Expected vertexwise cube-enumeration discrepancy was not reproduced."

    print("P determinant = -1; P is unimodular.")
    print("P H_M2 = H_M3 P: PASS.")
    print("P a_M2 = a_M3: PASS; the full affine maps are conjugate on the torus.")
    print(f"M2 cube enumeration: {len(edges_fn(models['M2']['H']))} segments, {len(rows2)} endpoint germs.")
    print(f"M3 cube enumeration: {len(edges_fn(models['M3']['H']))} segments, {len(rows3)} endpoint germs.")
    print(f"Transported M2 pair counts: {dict(sorted(mapped_counts.items()))}.")
    print(f"Independently enumerated M3 pair counts: {dict(sorted(target_counts.items()))}.")
    print("CONFIRMED: raw finite-cube endpoint-germ signatures do NOT agree under P.")
    print("Interpretation: P is a torus automorphism but does not preserve the chosen fundamental cube; cube-clipped segment lists are coordinate-domain data.")
    print("This discrepancy is not a topological non-equivalence result. A valid comparison requires transporting the domain/segments or rebuilding a P-adapted fundamental domain.")
    print("Scope: exact finite endpoint-germ pair counts only; no complete-link or global-topology claim.")


if __name__ == "__main__":
    main()
