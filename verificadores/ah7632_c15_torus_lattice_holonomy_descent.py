#!/usr/bin/env python3
"""AH.7.632-C15: audit which tested linear maps descend to affine torus models."""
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


def inverse(A):
    M = [A[i][:] + [Q(int(i == j)) for j in range(4)] for i in range(4)]
    for col in range(4):
        pivot = next(r for r in range(col, 4) if M[r][col])
        M[col], M[pivot] = M[pivot], M[col]
        p = M[col][col]
        M[col] = [x / p for x in M[col]]
        for r in range(4):
            if r != col:
                q = M[r][col]
                M[r] = [M[r][c] - q * M[col][c] for c in range(8)]
    return [row[4:] for row in M]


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
    total_lattice = total_centralizer = total_graph = 0
    for name, (H_raw, _a) in MODELS.items():
        H = [[Q(x) for x in row] for row in H_raw]
        rows = records(H_raw)
        baseline = signature(candidate_graph(rows))
        lattice_maps = []
        centralizing_maps = []
        for label, A in maps:
            det = determinant(A)
            preserves_lattice = all(x.denominator == 1 for row in A for x in row) and abs(det) == 1
            if not preserves_lattice:
                continue
            lattice_maps.append(label)
            if matmul(A, H) == matmul(H, A):
                centralizing_maps.append((label, A))
                transformed = [(e, s, v, mat_vec(A, d)) for e, s, v, d in rows]
                assert signature(candidate_graph(transformed)) == baseline, (name, label, "graph changed")
        assert any(label == "identity" for label in lattice_maps)
        assert any(label == "identity" for label, _ in centralizing_maps)
        total_lattice += len(lattice_maps)
        total_centralizer += len(centralizing_maps)
        total_graph += len(centralizing_maps)
        print(f"{name}: lattice automorphisms from family={lattice_maps}; commuting with H={ [x[0] for x in centralizing_maps] }; graph checks={len(centralizing_maps)}.")
    print(f"PASS: 3 models; {total_lattice} model-map lattice-preservation cases; {total_centralizer} centralizer cases; {total_graph} exact graph comparisons.")
    print("Criterion: A in GL(4,Z) preserves the translation lattice; AH=HA preserves the linear holonomy generator in these fixed coordinates.")
    print("Scope: only the seven maps explicitly tested and the linear part H. This does not check the affine translation vector a, conjugation between different models, or the full quotient action.")
    

if __name__ == "__main__":
    main()
