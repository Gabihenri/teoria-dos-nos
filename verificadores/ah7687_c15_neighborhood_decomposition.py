#!/usr/bin/env python3
"""AH.7.687-C15: certify the decomposition induced by the isolate neighborhood."""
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

def audit(label, adj, expected_n, expected_separator_edges):
    core = max(components(adj, set(adj)), key=len)
    assert len(core) == expected_n
    # The degree-three vertex is the unique vertex whose removal star is
    # the minimum edge cut, established in AH.685.
    degree_three = [u for u in core if len(adj[u] & core) == 3]
    assert len(degree_three) == 1, (label, degree_three)
    v = degree_three[0]
    neighborhood = adj[v] & core
    assert len(neighborhood) == 3
    residual = components(adj, core - neighborhood)
    sizes = sorted(map(len, residual))
    assert sizes == [1, expected_n - 4], (label, sizes)
    assert any(part == {v} for part in residual)
    rest = next(part for part in residual if v not in part)
    assert len(components(adj, rest)) == 1
    separator_edges = sum(1 for u in neighborhood for w in adj[u]
                          if w in neighborhood and repr(u) < repr(w))
    assert separator_edges == expected_separator_edges
    isolate_incidence = sum(1 for u in neighborhood if v in adj[u])
    assert isolate_incidence == 3
    outside_incidence = [len(adj[u] & rest) for u in sorted(neighborhood, key=repr)]
    print(label, "isolated_vertex", repr(v))
    print(label, "neighborhood_separator", repr(sorted(neighborhood, key=repr)))
    print(label, "residual_component_sizes", sizes)
    print(label, "separator_induced_edges", separator_edges)
    print(label, "separator_vertices_adjacent_to_isolate", isolate_incidence)
    print(label, "separator_to_large_component_edge_counts", outside_incidence)
    print(label, "AH.687 PASS")

audit("transported", base["gt"], 10, 1)
audit("standard", base["gs"], 23, 3)
print("Scope: decomposition of finite adjacency components by the isolate neighborhood; no topological conclusion.")
