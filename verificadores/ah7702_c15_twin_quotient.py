#!/usr/bin/env python3
"""AH.7.702-C15: quotient of the incidence core by L-side true-twin classes."""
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

g = incidence(base["gs"], 23)
S = sorted((v for v in g if v[0] == "S"), key=repr)
L = [v for v in g if v[0] == "L"]
by_neighborhood = {}
for v in L:
    by_neighborhood.setdefault(frozenset(g[v]), []).append(v)
classes = sorted(by_neighborhood.items(), key=lambda item: (len(item[1]), repr(sorted(item[0], key=repr))))
assert sorted(len(vs) for _, vs in classes) == [4,5,6]
quotient = {f"C{i}": set() for i in range(3)}
for i, (neighborhood, members) in enumerate(classes):
    quotient[f"C{i}"] = {f"S{S.index(s)}" for s in neighborhood}
    print("class", f"C{i}", "size", len(members), "neighbors", sorted(quotient[f"C{i}"]))
for i, s in enumerate(S):
    quotient[f"S{i}"] = {f"C{j}" for j, (neighborhood, _) in enumerate(classes) if s in neighborhood}
edges = sum(len(vs) for k, vs in quotient.items() if k.startswith("C"))
print("quotient_vertices", len(quotient))
print("quotient_edges", edges)
print("quotient_degree_profile", sorted(len(vs) for vs in quotient.values()))
print("separator_degrees", [len(quotient[f"S{i}"]) for i in range(3)])
assert len(quotient) == 6
assert edges == 7
assert sorted(len(vs) for vs in quotient.values()) == [2,2,2,2,2,3]
assert [len(quotient[f"S{i}"]) for i in range(3)] == [2,2,3]
print("AH.702 PASS: quotient is a six-vertex, seven-edge bipartite graph with degree profile [2,2,2,2,2,3].")
print("Scope: quotient of finite standard incidence core by exact L-side neighborhood classes; no topological conclusion.")

# Trigger CI for the quotient classification.
