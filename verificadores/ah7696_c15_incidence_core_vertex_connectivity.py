#!/usr/bin/env python3
"""AH.7.696-C15: small vertex-cut audit for incidence cores."""
import itertools, runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7676_c15_independent_cramer_adjacency_audit.py"))

def components(adj, vertices):
    unseen, out = set(vertices), []
    while unseen:
        root = min(unseen, key=repr)
        stack, part = [root], set()
        while stack:
            u = stack.pop()
            if u in part:
                continue
            part.add(u)
            stack.extend((adj[u] & unseen) - part)
        unseen -= part
        out.append(part)
    return out

def incidence(adj, n):
    core = max(components(adj, set(adj)), key=len)
    assert len(core) == n
    iso = [v for v in core if len(adj[v] & core) == 3]
    assert len(iso) == 1
    sep = sorted(adj[iso[0]] & core, key=repr)
    residual = components(adj, core - set(sep))
    large = next(c for c in residual if iso[0] not in c)
    S = [("S", i) for i in range(3)]
    L = [("L", repr(v)) for v in sorted(large, key=repr)]
    graph = {v: set() for v in S + L}
    for i, s in enumerate(sep):
        for v in adj[s] & large:
            x = ("L", repr(v))
            graph[("S", i)].add(x)
            graph[x].add(("S", i))
    active = {v for v in graph if len(graph[v]) > 1}
    return {v: graph[v] & active for v in active}

def audit(label, graph, expected):
    vertices = sorted(graph, key=repr)
    assert len(components(graph, set(vertices))) == 1
    cuts = []
    for k in range(1, 7):
        for subset in itertools.combinations(vertices, k):
            remaining = set(vertices) - set(subset)
            if len(components(graph, remaining)) > 1:
                cuts.append(subset)
        if cuts:
            break
    assert k == expected, f"{label}: expected connectivity {expected}, found {k} within search bound"
    assert cuts
    print(label, "vertex_connectivity_at_most_3", k)
    print(label, "minimum_cut_count", len(cuts))
    print(label, "minimum_cut_sizes_after_removal", sorted([len(c) for c in components(graph, set(vertices)-set(cuts[0]))]))
    print(label, "sample_minimum_cut", [repr(v) for v in cuts[0]])
    print(label, "AH.696 PASS")

transported = incidence(base["gt"], 10)
standard = incidence(base["gs"], 23)
audit("transported", transported, 3)
audit("standard", standard, 4)
print("Scope: vertex connectivity of finite bridge-free incidence cores only; no topological conclusion.")
