#!/usr/bin/env python3
"""AH.7.700-C15: classify the complement of the two minimum-cut leaf sets."""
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
leaf_union = cuts[0][1] | cuts[1][1]
large_side = {v for v in graph if v[0] == "L"}
complement = large_side - leaf_union
print("large_side_size", len(large_side))
print("leaf_union_size", len(leaf_union))
print("complement_size", len(complement))
print("complement_labels", sorted(map(repr, complement)))
print("complement_degrees", sorted(len(graph[v]) for v in complement))
for v in sorted(complement, key=repr):
    print("complement_vertex", repr(v), "degree", len(graph[v]),
          "separator_neighbors", sorted(map(repr, graph[v])))
assert len(large_side) == 15
assert len(leaf_union) == 11
assert len(complement) == 4
assert all(len(graph[v]) >= 2 for v in complement)
print("AH.700 PASS: four non-leaf vertices classified exactly.")
print("Scope: finite standard bridge-free incidence core only; no topological conclusion.")
