#!/usr/bin/env python3
"""AH.7.699-C15: overlap and union of isolated labels across minimum cuts."""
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

graph = incidence(base["gs"], 23)
vertices = sorted(graph, key=repr)
cuts = []
for pair in itertools.combinations(vertices, 2):
    parts = components(graph, set(vertices) - set(pair))
    if len(parts) > 1:
        leaves = {next(iter(p)) for p in parts if len(p) == 1}
        cuts.append((pair, leaves))
assert len(cuts) == 2
cuts.sort(key=lambda item: tuple(sorted(item[0], key=repr)))
for i, (pair, leaves) in enumerate(cuts, 1):
    print("cut", i, "labels", [repr(v) for v in pair])
    print("cut", i, "isolated_labels", sorted(map(repr, leaves)))
a, b = cuts[0][1], cuts[1][1]
intersection, union = a & b, a | b
print("isolated_set_sizes", [len(a), len(b)])
print("intersection_size", len(intersection))
print("intersection_labels", sorted(map(repr, intersection)))
print("union_size", len(union))
print("symmetric_difference_size", len(a ^ b))
assert len(a) == 6 and len(b) == 5
assert not intersection
assert len(union) == 11 and len(a ^ b) == 11
print("AH.699 PASS: isolated-label sets are disjoint and their union has 11 vertices.")
print("Scope: finite standard bridge-free incidence core only; no topological conclusion.")

# CI trigger: revalidate the exact isolated-label comparison.
