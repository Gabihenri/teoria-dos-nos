#!/usr/bin/env python3
"""AH.7.633-C15: affine translation compatibility for candidate torus automorphisms."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7628_c15_candidate_partial_matching.py"))
MODELS = base["MODELS"]
records = base["records"]
candidate_graph = base["candidate_graph"]


def identity():
    return [[Q(int(i == j)) for j in range(4)] for i in range(4)]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def determinant(A):
    M = [row[:] for row in A]
    det = Q(1)
    for col in range(4):
        pivot = next((r for r in range(col, 4) if M[r][col]), None)
        if pivot is None:
            return Q(0)
        if pivot != col:
            M[col], M[pivot] = M[pivot], M[col]
            det = -det
        p = M[col][col]
        det *= p
        for r in range(col + 1, 4):
            factor = M[r][col] / p
            for c in range(col + 1, 4):
                M[r][c] -= factor * M[col][c]
    return det


def mat_vec(A, v):
    return tuple(sum(A[i][j] * v[j] for j in range(4)) for i in range(4))


def signature(graph):
    return {v: tuple(sorted((g, tuple(sorted(ns))) for g, ns in adj.items()))
            for v, adj in graph.items()}


def family():
    I = identity()
    maps = [("identity", I)]
    D = [r[:] for r in I]; D[0][0] = Q(2)
    maps.append(("rational diagonal scaling", D))
    R = [r[:] for r in I]; R[0][0] = Q(-1)
    maps.append(("reflection", R))
    P = [[Q(int(j == (1 if i == 0 else 0 if i == 1 else i))) for j in range(4)] for i in range(4)]
    maps.append(("coordinate transposition", P))
    S = [r[:] for r in I]; S[0][1] = Q(1, 2)
    maps.append(("half-rational shear", S))
    T = [r[:] for r in I]; T[0][1], T[1][2], T[2][3] = Q(2, 3), Q(-3, 2), Q(5, 4)
    maps.append(("rational triangular shear", T))
    C = [[Q(1),Q(1,2),Q(0),Q(0)],
         [Q(0),Q(1),Q(1,3),Q(0)],
         [Q(0),Q(0),Q(1),Q(1,5)],
         [Q(0),Q(0),Q(0),Q(3,2)]]
    maps.append(("rational upper triangular", C))
    return maps


def main():
    maps = family()
    total_lattice = total_linear = total_affine = total_graph = 0
    for name, (H_raw, a_raw) in MODELS.items():
        H = [[Q(x) for x in row] for row in H_raw]
        a = tuple(Q(x) for x in a_raw)
        rows = records(H_raw)
        baseline = signature(candidate_graph(rows))
        lattice_labels, linear_labels, affine_labels = [], [], []
        for label, A in maps:
            det = determinant(A)
            lattice = all(x.denominator == 1 for row in A for x in row) and abs(det) == 1
            if not lattice:
                continue
            lattice_labels.append(label)
            if matmul(A, H) != matmul(H, A):
                continue
            linear_labels.append(label)
            moved_a = mat_vec(A, a)
            if any((moved_a[i] - a[i]).denominator != 1 or int(moved_a[i] - a[i]) % 2 for i in range(4)):
                continue
            affine_labels.append(label)
            transformed = [(e, s, v, mat_vec(A, d)) for e, s, v, d in rows]
            assert signature(candidate_graph(transformed)) == baseline, (name, label, "candidate graph changed")
        assert "identity" in affine_labels
        total_lattice += len(lattice_labels)
        total_linear += len(linear_labels)
        total_affine += len(affine_labels)
        total_graph += len(affine_labels)
        print(f"{name}: lattice={lattice_labels}; linear-holonomy={linear_labels}; full-affine-compatible={affine_labels}.")
    print(f"PASS: 3 models; {total_lattice} lattice cases; {total_linear} linear-holonomy cases; {total_affine} affine-translation cases; {total_graph} exact graph comparisons.")
    print("Affine criterion: for A in GL(4,Z) commuting with H, conjugation preserves x -> Hx+a/2 on R^4/Z^4 exactly when A a - a belongs to 2 Z^4.")
    print("Scope: seven explicit matrices and the affine models encoded in AH.583. This is not a classification of all affine torus automorphisms or model conjugacies.")


if __name__ == "__main__":
    main()
