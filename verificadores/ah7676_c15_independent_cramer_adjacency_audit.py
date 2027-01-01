#!/usr/bin/env python3
"""AH.7.676-C15: independent Cramer-rule audit of pair-plane adjacency witnesses."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
geo = runpy.run_path(str(ROOT / "verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
base = geo["base"]
P, Pinv = base["P"], base["Pinv"]
Tp, Sp = geo["Tp"], geo["Sp"]

def det(A):
    A = [[Q(x) for x in row] for row in A]
    n = len(A)
    if n == 0:
        return Q(1)
    total = Q(0)
    for j in range(n):
        minor = [row[:j] + row[j+1:] for row in A[1:]]
        total += (-1 if j % 2 else 1) * A[0][j] * det(minor)
    return total

def solve_cramer(rows):
    A = [[Q(x) for x in n] for n, _ in rows]
    b = [Q(k, 2) for _, k in rows]
    d = det(A)
    if d == 0:
        return None
    out = []
    for j in range(4):
        B = [row[:] for row in A]
        for i in range(4):
            B[i][j] = b[i]
        out.append(det(B) / d)
    return tuple(out)

def y_normal(n):
    return tuple(sum(Q(P[i][j]) * Q(n[i]) for i in range(4)) for j in range(4))

def key(plane):
    n, k = plane
    n = tuple(Q(x) for x in n)
    k = Q(k)
    first = next(x for x in n if x)
    return tuple(x / first for x in n), k / first

axes = tuple(tuple(Q(int(i == j)) for j in range(4)) for i in range(4))
boundary = tuple((axes[i], Q(k)) for i in range(4) for k in (0, 1))
# The model's plane records use n.x=k/2; convert cube facets y_i=0,1 accordingly.
boundary = tuple((n, 2*k) for n, k in boundary)
boundary_keys = {key(p) for p in boundary}

def cube_planes(records):
    out = {}
    for n, k in records:
        p = (y_normal(n), Q(k))
        out.setdefault(key(p), p)
    return out

def graph(records, expected_nodes, expected_edges):
    allp = cube_planes(records)
    nodes = {k: p for k, p in allp.items() if k not in boundary_keys}
    b = tuple(boundary)
    adj = {k: set() for k in nodes}
    witnesses = Counter()
    for u, v in combinations(sorted(nodes, key=repr), 2):
        for r, s in combinations(b, 2):
            x = solve_cramer((nodes[u], nodes[v], r, s))
            if x is not None and all(0 <= z <= 1 for z in x):
                adj[u].add(v)
                adj[v].add(u)
                witnesses[(u, v)] += 1
    edges = sum(map(len, adj.values())) // 2
    degrees = Counter(map(len, adj.values()))
    assert len(nodes) == expected_nodes, (len(nodes), expected_nodes)
    assert edges == expected_edges, (edges, expected_edges)
    assert all(v in adj[u] and u in adj[v] for u in adj for v in adj[u])
    print("nodes", len(nodes), "edges", edges)
    print("degree histogram", dict(sorted(degrees.items())))
    print("witness multiplicities", dict(sorted(Counter(witnesses.values()).items())))
    print("independent Cramer audit PASS")
    return adj

# AH.675 uses the same geometric families, but a separately implemented determinant solver.
gt = graph(Tp, 48, 30)
gs = graph(Sp, 31, 156)
assert Counter(map(len, gt.values())) == Counter({0:38, 8:3, 7:2, 5:3, 4:1, 3:1})
assert Counter(map(len, gs.values())) == Counter({0:8, 13:4, 14:4, 16:4, 15:3, 11:1, 10:1, 9:1, 6:1, 3:1, 17:1, 19:1, 20:1})
print("PASS: both AH.675 edge counts and degree multisets independently reproduced.")
print("Scope: exact finite pair-plane witnesses; no global topological conclusion.")
