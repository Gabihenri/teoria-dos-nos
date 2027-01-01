#!/usr/bin/env python3
"""AH.7.684-C15: exact edge-connectivity and minimum edge-cut audit."""
from itertools import combinations
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7676_c15_independent_cramer_adjacency_audit.py"))

def components(adj, vertices):
    unseen = set(vertices)
    out = []
    while unseen:
        root = min(unseen, key=repr)
        stack, comp = [root], set()
        while stack:
            u = stack.pop()
            if u in comp:
                continue
            comp.add(u)
            stack.extend((adj[u] & unseen) - comp)
        unseen -= comp
        out.append(comp)
    return out

def edge_cut_components(adj, vertices, removed_edges):
    remaining = {u: set(adj[u]) & vertices for u in vertices}
    for u, v in removed_edges:
        remaining[u].discard(v)
        remaining[v].discard(u)
    return components(remaining, vertices)

def edge_connectivity(adj, vertices):
    edges = sorted((u, v) for u in vertices for v in adj[u] if repr(u) < repr(v))
    for k in range(1, len(edges) + 1):
        cuts = []
        for chosen in combinations(edges, k):
            parts = edge_cut_components(adj, vertices, chosen)
            if len(parts) > 1:
                cuts.append((chosen, parts))
        if cuts:
            return k, cuts, edges
    raise AssertionError("connected graph has no edge cut")

for label, adj, expected_n in (("transported", base["gt"], 10), ("standard", base["gs"], 23)):
    comps = components(adj, set(adj))
    core = max(comps, key=len)
    assert len(core) == expected_n
    k, cuts, edges = edge_connectivity(adj, core)
    print(label, "core_vertices", len(core), "core_edges", len(edges))
    print(label, "edge_connectivity", k)
    print(label, "minimum_edge_cut_count", len(cuts))
    print(label, "first_cut_edge_keys", repr(cuts[0][0]))
    print(label, "first_cut_component_sizes", sorted(len(p) for p in cuts[0][1]))
    print(label, "AH.684 PASS")
print("Scope: edge connectivity of the nontrivial finite adjacency components only; no topological conclusion.")
