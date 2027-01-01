#!/usr/bin/env python3
"""AH.7.695-C15: articulation-point audit of bridge-free incidence cores."""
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

def articulation_points(graph):
    timer, tin, low, out = 0, {}, {}, set()
    def dfs(v, parent=None):
        nonlocal timer
        timer += 1
        tin[v] = low[v] = timer
        children = 0
        for w in graph[v]:
            if w == parent:
                continue
            if w in tin:
                low[v] = min(low[v], tin[w])
            else:
                dfs(w, v)
                low[v] = min(low[v], low[w])
                if parent is not None and low[w] >= tin[v]:
                    out.add(v)
                children += 1
        if parent is None and children > 1:
            out.add(v)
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

def bridge_free_core(graph):
    active = {v for v in graph if len(graph[v]) > 1}
    return {v: graph[v] & active for v in active}

def audit(label, graph, expected_vertices, expected_edges, expected_profile):
    assert len(graph) == expected_vertices
    assert sum(map(len, graph.values())) // 2 == expected_edges
    assert sorted(map(len, graph.values())) == expected_profile
    assert bridges(graph) == []
    aps = articulation_points(graph)
    comps_after = []
    for v in sorted(aps, key=repr):
        comps_after.append((v, sorted(len(c) for c in components(graph, set(graph) - {v}))))
    print(label, "articulation_points", len(aps))
    print(label, "articulation_labels", sorted(map(repr, aps)))
    print(label, "components_after_each_articulation", [(repr(v), sizes) for v, sizes in comps_after])
    print(label, "biconnected", not aps)
    print(label, "AH.695 PASS")

transported_full = incidence(base["gt"], 10)
standard_full = incidence(base["gs"], 23)
transported = bridge_free_core(transported_full)
standard = bridge_free_core(standard_full)
audit("transported", transported, 9, 18, [3,3,3,3,3,3,6,6,6])
audit("standard", standard, 18, 34, [2]*11 + [3]*4 + [9,10,15])
print("Scope: articulation structure of finite bridge-free incidence cores only; no topological conclusion.")
