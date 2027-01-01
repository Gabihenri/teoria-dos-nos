#!/usr/bin/env python3
"""AH.7.692-C15: bipartite incidence graph connectivity and bridge audit."""
import runpy
from collections import deque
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

def bridge_count(graph):
    timer = 0
    tin, low, bridges = {}, {}, []
    def dfs(v, parent=None):
        nonlocal timer
        timer += 1
        tin[v] = low[v] = timer
        for w in graph[v]:
            if w == parent:
                continue
            if w in tin:
                low[v] = min(low[v], tin[w])
            else:
                dfs(w, v)
                low[v] = min(low[v], low[w])
                if low[w] > tin[v]:
                    bridges.append((v, w))
    for v in graph:
        if v not in tin:
            dfs(v)
    return bridges

def audit(label, adj, n, expected_separator_degrees, expected_large_profile):
    core = max(components(adj, set(adj)), key=len)
    assert len(core) == n
    isolates = [v for v in core if len(adj[v] & core) == 3]
    assert len(isolates) == 1
    isolate = isolates[0]
    sep = sorted(adj[isolate] & core, key=repr)
    residual = components(adj, core - set(sep))
    large = next(c for c in residual if isolate not in c)
    left = [("S", i) for i in range(len(sep))]
    right = [("L", repr(v)) for v in sorted(large, key=repr)]
    graph = {v: set() for v in left + right}
    for i, s in enumerate(sep):
        for v in adj[s] & large:
            node = ("L", repr(v))
            graph[("S", i)].add(node)
            graph[node].add(("S", i))
    assert all(graph[v] for v in graph)
    comps = components(graph, set(graph))
    bridges = bridge_count(graph)
    sep_degrees = [len(graph[v]) for v in left]
    large_degrees = sorted(len(graph[v]) for v in right)
    assert sep_degrees == expected_separator_degrees
    assert large_degrees == expected_large_profile
    assert len(comps) == 1
    print(label, "bipartite_vertices", len(graph), "edges", sum(map(len, graph.values())) // 2)
    print(label, "separator_side_degrees", sep_degrees)
    print(label, "large_side_multiplicity_profile", large_degrees)
    print(label, "connected_components", len(comps), "bridges", len(bridges))
    print(label, "AH.692 PASS")

audit("transported", base["gt"], 10, [6,6,6], [3,3,3,3,3,3])
audit("standard", base["gs"], 23, [10,12,16], [1]*4 + [2]*11 + [3]*4)
print("Scope: bipartite incidence graph of finite adjacency data only; no topological conclusion.")
