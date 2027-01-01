#!/usr/bin/env python3
"""AH.7.693-C15: classify bridges and bridge-removal blocks in incidence graphs."""
import runpy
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

def find_bridges(graph):
    timer, tin, low, out = 0, {}, {}, []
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
                    out.append((v, w))
    for v in graph:
        if v not in tin:
            dfs(v)
    return out

def audit(label, adj, n, expected_bridge_count):
    core = max(components(adj, set(adj)), key=len)
    assert len(core) == n
    candidates = [v for v in core if len(adj[v] & core) == 3]
    assert len(candidates) == 1
    isolate = candidates[0]
    sep = sorted(adj[isolate] & core, key=repr)
    residual = components(adj, core - set(sep))
    large = next(c for c in residual if isolate not in c)
    S = [("S", i) for i in range(len(sep))]
    L = [("L", repr(v)) for v in sorted(large, key=repr)]
    graph = {v: set() for v in S + L}
    for i, s in enumerate(sep):
        for v in adj[s] & large:
            x = ("L", repr(v))
            graph[("S", i)].add(x)
            graph[x].add(("S", i))
    bridges = find_bridges(graph)
    assert len(bridges) == expected_bridge_count
    reduced = {v: set(neighbors) for v, neighbors in graph.items()}
    for a, b in bridges:
        reduced[a].remove(b)
        reduced[b].remove(a)
    blocks = components(reduced, set(reduced))
    endpoints = []
    for a, b in sorted(bridges, key=repr):
        endpoints.append((a, b, len(graph[a]), len(graph[b])))
    print(label, "bridge_count", len(bridges))
    print(label, "bridge_endpoint_profiles_(node,node,original_degrees)", endpoints)
    print(label, "components_after_bridge_removal", sorted([len(x) for x in blocks]))
    print(label, "bridge_free_component_count", len(blocks))
    assert sum(len(x) for x in blocks) == len(graph)
    print(label, "AH.693 PASS")

audit("transported", base["gt"], 10, 0)
audit("standard", base["gs"], 23, 4)
print("Scope: bridge structure of finite bipartite incidence graphs only; no topological conclusion.")
