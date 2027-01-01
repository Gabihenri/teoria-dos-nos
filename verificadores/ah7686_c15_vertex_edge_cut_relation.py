#!/usr/bin/env python3
"""AH.7.686-C15: compare unique minimum vertex and edge cuts."""
from itertools import combinations
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7676_c15_independent_cramer_adjacency_audit.py"))

def comps(adj, vertices):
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

def key(u):
    return repr(u)

def min_vertex_cuts(adj, core):
    ordered = sorted(core, key=key)
    for k in range(1, len(ordered)):
        cuts = [set(c) for c in combinations(ordered, k)
                if len(comps(adj, core - set(c))) > 1]
        if cuts:
            return k, cuts
    raise AssertionError("no vertex cut")

def min_edge_cut(adj, core):
    edges = sorted({tuple(sorted((u, v), key=key))
                    for u in core for v in adj[u] if v in core}, key=repr)
    for k in range(1, len(edges) + 1):
        cuts = []
        for chosen in combinations(edges, k):
            remaining = {u: set(adj[u]) & core for u in core}
            for u, v in chosen:
                remaining[u].discard(v)
                remaining[v].discard(u)
            unseen, count = set(core), 0
            while unseen:
                count += 1
                root = unseen.pop()
                stack = [root]
                while stack:
                    x = stack.pop()
                    nxt = remaining[x] & unseen
                    unseen -= nxt
                    stack.extend(nxt)
            if count > 1:
                cuts.append(set(chosen))
        if cuts:
            return k, cuts
    raise AssertionError("no edge cut")

for label, adj, n in (("transported", base["gt"], 10), ("standard", base["gs"], 23)):
    core = max(comps(adj, set(adj)), key=len)
    assert len(core) == n
    kv, vcuts = min_vertex_cuts(adj, core)
    ke, ecuts = min_edge_cut(adj, core)
    assert kv == ke == 3
    assert len(vcuts) == len(ecuts) == 1
    vcut, ecut = vcuts[0], ecuts[0]
    isolated_candidates = [u for u in core if {tuple(sorted((u, v), key=key))
                           for v in adj[u] if v in core} == ecut]
    assert len(isolated_candidates) == 1
    isolated = isolated_candidates[0]
    print(label, "minimum_vertex_cut_size", kv)
    print(label, "minimum_edge_cut_size", ke)
    print(label, "unique_vertex_cut", repr(sorted(vcut, key=key)))
    print(label, "unique_edge_cut", repr(sorted(ecut, key=repr)))
    print(label, "edge_isolated_vertex", repr(isolated))
    print(label, "isolated_vertex_in_minimum_vertex_cut", isolated in vcut)
    print(label, "vertex_cut_intersection_with_isolate_neighbors",
          len(vcut & (adj[isolated] & core)))
    print(label, "AH.686 PASS")
print("Scope: relation between minimum cuts in finite adjacency graphs only; no topological conclusion.")
