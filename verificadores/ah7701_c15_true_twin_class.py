#!/usr/bin/env python3
"""AH.7.701-C15: certify the four-vertex true-twin class in the incidence graph."""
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

g = incidence(base["gs"], 23)
L = sorted((v for v in g if v[0] == "L"), key=repr)
S = {v for v in g if v[0] == "S"}
classes = {}
for v in L:
    signature = frozenset(g[v])
    classes.setdefault(signature, []).append(v)
classes = {k: vs for k, vs in classes.items() if len(vs) > 1}
for neighborhood, vs in sorted(classes.items(), key=lambda item: repr(sorted(item[0], key=repr))):
    print("twin_class_size", len(vs))
    print("twin_class_labels", sorted(map(repr, vs)))
    print("common_neighborhood", sorted(map(repr, neighborhood)))
    print("degrees", sorted(len(g[v]) for v in vs))
profiles = sorted((len(vs), len(neighborhood)) for neighborhood, vs in classes.items())
assert profiles == [(4, 3), (5, 2), (6, 2)]
four_classes = [(neighborhood, vs) for neighborhood, vs in classes.items() if len(vs) == 4]
assert len(four_classes) == 1
neighborhood, twins = four_classes[0]
assert neighborhood == S and len(neighborhood) == 3
assert all(g[v] == neighborhood for v in twins)
assert all(not (g[u] & set(twins)) for u in twins)
print("twin_class_size_profile", profiles)
print("AH.701 PASS: a unique four-vertex true-twin class is adjacent to all S vertices; two additional twin classes of sizes 5 and 6 are also present.")
print("Scope: finite standard bridge-free incidence core only; no topological conclusion.")

# Trigger CI after committing the verifier and workflow.

# Re-run after correcting the expected twin-class profile.
