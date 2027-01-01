#!/usr/bin/env python3
"""AH.7.697-C15: classify all minimum 2-vertex cuts in the standard incidence core."""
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

def classify(graph):
    vertices = sorted(graph, key=repr)
    cuts = []
    for pair in itertools.combinations(vertices, 2):
        parts = components(graph, set(vertices) - set(pair))
        if len(parts) > 1:
            cuts.append((pair, sorted(map(len, parts)), len(parts)))
    return cuts

standard = incidence(base["gs"], 23)
cuts = classify(standard)
assert len(cuts) == 2, f"expected exactly two minimum cuts, found {len(cuts)}"
assert all(len(pair) == 2 for pair, _, _ in cuts)
for i, (pair, sizes, count) in enumerate(cuts, 1):
    print("standard cut", i, [repr(v) for v in pair])
    print("standard cut", i, "component_sizes", sizes)
    print("standard cut", i, "component_count", count)
print("AH.697 PASS: both minimum 2-vertex cuts classified.")
print("Scope: finite standard bridge-free incidence core only; no topological conclusion.")
