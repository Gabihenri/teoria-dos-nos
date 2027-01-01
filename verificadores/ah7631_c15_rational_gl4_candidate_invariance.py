#!/usr/bin/env python3
"""AH.7.631-C15: candidate-graph invariance under rational GL(4,Q) test families."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7628_c15_candidate_partial_matching.py"))
MODELS = base["MODELS"]
records = base["records"]
candidate_graph = base["candidate_graph"]


def determinant(A):
    M = [list(row) for row in A]
    n = len(M)
    det = Q(1)
    for col in range(n):
        pivot = next((r for r in range(col, n) if M[r][col]), None)
        if pivot is None:
            return Q(0)
        if pivot != col:
            M[col], M[pivot] = M[pivot], M[col]
            det = -det
        p = M[col][col]
        det *= p
        for r in range(col + 1, n):
            factor = M[r][col] / p
            for c in range(col + 1, n):
                M[r][c] -= factor * M[col][c]
    return det


def mat_vec(A, v):
    return tuple(sum(A[i][j] * v[j] for j in range(4)) for i in range(4))


def graph_signature(graph):
    return {
        vertex: tuple(sorted((g, tuple(sorted(ns))) for g, ns in adjacency.items()))
        for vertex, adjacency in graph.items()
    }


def transformation_family():
    I = [[Q(int(i == j)) for j in range(4)] for i in range(4)]
    maps = [("identity", I)]
    D = [row[:] for row in I]
    D[0][0] = Q(2)
    maps.append(("rational diagonal scaling", D))
    R = [row[:] for row in I]
    R[0][0] = Q(-1)
    maps.append(("orientation-reversing reflection", R))
    P = [[Q(int(j == (1 if i == 0 else 0 if i == 1 else i))) for j in range(4)] for i in range(4)]
    maps.append(("coordinate transposition", P))
    S = [row[:] for row in I]
    S[0][1] = Q(1, 2)
    maps.append(("half-rational shear", S))
    T = [row[:] for row in I]
    T[0][1], T[1][2], T[2][3] = Q(2, 3), Q(-3, 2), Q(5, 4)
    maps.append(("rational triangular shear", T))
    C = [
        [Q(1), Q(1, 2), Q(0), Q(0)],
        [Q(0), Q(1), Q(1, 3), Q(0)],
        [Q(0), Q(0), Q(1), Q(1, 5)],
        [Q(0), Q(0), Q(0), Q(3, 2)],
    ]
    maps.append(("rational upper-triangular map", C))
    return maps


def main():
    maps = transformation_family()
    for label, A in maps:
        det = determinant(A)
        assert det != 0, (label, "matrix is singular")
        print(f"{label}: det={det}.")
    models = comparisons = total_germs = 0
    for name, (H, _a) in MODELS.items():
        rows = records(H)
        reference = graph_signature(candidate_graph(rows))
        for label, A in maps:
            transformed = [(e, s, v, mat_vec(A, d)) for e, s, v, d in rows]
            observed = graph_signature(candidate_graph(transformed))
            assert observed == reference, (name, label, "candidate graph changed")
            comparisons += 1
        models += 1
        total_germs += len(rows)
        print(f"{name}: {len(rows)} germs; invariant under {len(maps)} rational invertible maps.")
    print(f"PASS: {models} models; {total_germs} germs; {comparisons} model-map comparisons.")
    print("Conclusion: the labeled opposite-ray candidate graph is invariant under all seven explicitly tested maps in GL(4,Q), including determinant not equal to 1 and negative determinant.")
    print("Scope: finite AH.583 models and the explicit rational matrix family only. The general preservation statement follows algebraically from invertibility; this finite test is not a proof of quotient-level or topological equivalence.")


if __name__ == "__main__":
    main()
