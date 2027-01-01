#!/usr/bin/env python3
"""AH.7.694-C15: bridge-free incidence core audit."""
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

def bridges(graph):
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
    return graph

def audit(label, graph, expected_core_size, expected_edges, expected_degrees, expected_bridges):
    assert len(bridges(graph)) == expected_bridges
    active = {v for v in graph if len(graph[v]) > 1}
    reduced = {v: graph[v] & active for v in active}
    assert len(reduced) == expected_core_size
    assert len(components(reduced, set(reduced))) == 1
    assert sum(map(len, reduced.values())) // 2 == expected_edges
    assert sorted(map(len, reduced.values())) == expected_degrees
    assert bridges(reduced) == []
    print(label, "bridge_free_core_vertices", len(reduced))
    print(label, "bridge_free_core_edges", expected_edges)
    print(label, "bridge_free_core_degree_profile", sorted(map(len, reduced.values())))
    print(label, "bridge_free_core_bridges", 0)
    print(label, "AH.694 PASS")

transported = incidence(base["gt"], 10)
standard = incidence(base["gs"], 23)
audit("transported", transported, 9, 18, [3,3,3,3,3,3,6,6,6], 0)
audit("standard", standard, 18, 34, [2]*11 + [3]*4 + [9,11,15], 4)
print("Scope: bridge-free core of finite bipartite incidence graphs only; no topological conclusion.")
