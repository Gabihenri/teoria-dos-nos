#!/usr/bin/env python3
"""AH.7.630-C15: invariance of candidate graph under exact invertible linear coordinate maps."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7628_c15_candidate_partial_matching.py"))
MODELS = base["MODELS"]
records = base["records"]
candidate_graph = base["candidate_graph"]


def mat_vec(A, v):
    return tuple(sum(A[i][j] * v[j] for j in range(4)) for i in range(4))


def graph_signature(graph):
    return {
        vertex: tuple(sorted((g, tuple(sorted(ns))) for g, ns in adjacency.items()))
        for vertex, adjacency in graph.items()
    }


def main():
    # Integer unimodular shears: determinant 1, hence invertible over Q.
    maps = []
    I = tuple(tuple(Q(int(i == j)) for j in range(4)) for i in range(4))
    maps.append(I)
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 0)):
        A = [list(row) for row in I]
        A[i][j] += 1
        maps.append(tuple(tuple(row) for row in A))
    models = tested = total_germs = 0
    for name, (H, a) in MODELS.items():
        rows = records(H)
        reference = graph_signature(candidate_graph(rows))
        for map_id, A in enumerate(maps):
            transformed = [(e, s, v, mat_vec(A, d)) for e, s, v, d in rows]
            observed = graph_signature(candidate_graph(transformed))
            assert observed == reference, (name, "candidate graph changed under invertible linear map", map_id)
            tested += 1
        models += 1
        total_germs += len(rows)
        print(f"{name}: {len(rows)} germs; graph preserved under {len(maps)} exact invertible linear maps.")
    print(f"PASS: {models} models; {total_germs} germs; {tested} model-map comparisons.")
    print("Conclusion: the opposite-ray candidate relation is invariant under the tested rational invertible linear coordinate maps.")
    print("Scope: four-dimensional rational coordinate representation used by AH.583; the maps preserve the quotient vertex labels and act on tangent vectors only. No claim of arbitrary nonlinear invariance or topological equivalence.")


if __name__ == "__main__":
    main()
