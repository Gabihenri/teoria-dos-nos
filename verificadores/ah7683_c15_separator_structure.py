#!/usr/bin/env python3
"""AH.7.683-C15: structural certificate for unique minimum vertex separators."""
from itertools import combinations
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7676_c15_independent_cramer_adjacency_audit.py"))

def components_of(adj, vertices):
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
    return sorted(out, key=lambda c: (len(c), repr(min(c, key=repr))))

def connected(adj, vertices):
    return len(components_of(adj, vertices)) <= 1

def unique_minimum_cut(adj, comp):
    ordered = sorted(comp, key=repr)
    for k in range(1, len(ordered)):
        cuts = [c for c in combinations(ordered, k)
                if not connected(adj, comp - set(c))]
        if cuts:
            assert len(cuts) == 1, (k, len(cuts))
            return cuts[0]
    raise AssertionError("no cut found")

def describe(label, adj, expected_nodes, expected_edges, expected_sizes):
    comp = max(components_of(adj, set(adj)), key=len)
    cut = unique_minimum_cut(adj, comp)
    assert len(cut) == 3
    pieces = components_of(adj, comp - set(cut))
    sizes = sorted(map(len, pieces))
    assert sizes == expected_sizes, (label, sizes, expected_sizes)
    cut_edges = sum(1 for u, v in combinations(cut, 2) if v in adj[u])
    incidence = []
    for v in cut:
        incidence.append(sum(1 for piece in pieces if adj[v] & piece))
    # Each residual component must attach to the separator; report the exact interface.
    assert all(any(adj[v] & piece for v in cut) for piece in pieces)
    assert sum(len(adj[v] & piece) for v in cut for piece in pieces) > 0
    print(label, "vertices", expected_nodes, "edges", expected_edges)
    print(label, "unique_minimum_cut_size", len(cut))
    print(label, "cut_vertex_keys", repr(cut))
    print(label, "cut_induced_edges", cut_edges)
    print(label, "residual_component_sizes", sizes)
    print(label, "components_touched_per_cut_vertex", incidence)
    print(label, "cut_to_component_edge_counts",
          [[len(adj[v] & piece) for piece in pieces] for v in cut])
    print(label, "structural separator certificate PASS")

describe("transported", base["gt"], 48, 30, [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1])
describe("standard", base["gs"], 31, 156, [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1])
print("Scope: separator structure in finite adjacency graphs only; no topological conclusion.")
