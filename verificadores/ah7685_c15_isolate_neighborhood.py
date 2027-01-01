#!/usr/bin/env python3
"""AH.7.685-C15: audit the degree and neighborhood of edge-cut isolates."""
from itertools import combinations
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7676_c15_independent_cramer_adjacency_audit.py"))

def components(adj, vertices, removed=()):
    remaining = {u: set(adj[u]) & vertices for u in vertices}
    for u, v in removed:
        remaining[u].discard(v)
        remaining[v].discard(u)
    unseen, result = set(vertices), []
    while unseen:
        root = min(unseen, key=repr)
        stack, part = [root], set()
        while stack:
            u = stack.pop()
            if u in part:
                continue
            part.add(u)
            stack.extend((remaining[u] & unseen) - part)
        unseen -= part
        result.append(part)
    return result

def edge_key(u, v):
    return (u, v) if repr(u) < repr(v) else (v, u)

def audit(label, adj, expected_n):
    core = max(components(adj, set(adj)), key=len)
    assert len(core) == expected_n
    edges = sorted({edge_key(u, v) for u in core for v in adj[u] if v in core}, key=repr)
    cuts = []
    for chosen in combinations(edges, 3):
        parts = components(adj, core, chosen)
        if len(parts) > 1:
            cuts.append((set(chosen), parts))
    assert len(cuts) == 1, (label, "minimum 3-edge cuts", len(cuts))
    cut, parts = cuts[0]
    singleton_parts = [p for p in parts if len(p) == 1]
    assert len(singleton_parts) == 1, (label, [len(p) for p in parts])
    isolated = next(iter(singleton_parts[0]))
    incident = {edge_key(isolated, v) for v in adj[isolated] if v in core}
    assert len(incident) == 3
    assert incident == cut, (label, "cut differs from isolate star")
    neighbors = sorted(adj[isolated] & core, key=repr)
    print(label, "isolated_vertex_key", repr(isolated))
    print(label, "isolated_vertex_degree", len(neighbors))
    print(label, "neighbor_keys", repr(neighbors))
    print(label, "incident_edge_keys", repr(sorted(incident, key=repr)))
    print(label, "remaining_component_size", expected_n - 1)
    print(label, "AH.685 PASS")

audit("transported", base["gt"], 10)
audit("standard", base["gs"], 23)
print("Scope: exact degree/neighborhood structure of graph isolates under minimum edge cuts; no topological conclusion.")
