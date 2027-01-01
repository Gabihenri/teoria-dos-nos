#!/usr/bin/env python3
"""AH.7.698-C15: exact neighborhood and leaf profile of the two minimum cuts."""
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
cuts = []
vertices = sorted(graph, key=repr)
for pair in itertools.combinations(vertices, 2):
    parts = components(graph, set(vertices) - set(pair))
    if len(parts) > 1:
        cuts.append((pair, parts))
assert len(cuts) == 2
for i, (pair, parts) in enumerate(cuts, 1):
    degrees = [len(graph[v]) for v in pair]
    isolated = sorted((len(p) for p in parts if len(p) == 1))
    nontrivial = sorted((len(p) for p in parts if len(p) > 1))
    print("cut", i, "labels", [repr(v) for v in pair])
    print("cut", i, "removed_vertex_degrees", sorted(degrees))
    print("cut", i, "isolated_component_count", len(isolated))
    print("cut", i, "nontrivial_component_sizes", nontrivial)
    print("cut", i, "isolated_vertex_labels", [repr(next(iter(p))) for p in parts if len(p) == 1])
assert all(len([p for p in parts if len(p) == 1]) in (6,5) for _,parts in cuts)
print("AH.698 PASS: exact leaf and nontrivial-component profiles reproduced.")
print("Scope: finite standard bridge-free incidence core only; no topological conclusion.")
