#!/usr/bin/env python3
"""AH.7.689-C15: labeled separator-to-component incidence audit."""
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

def audit(label, adj, expected_n, expected_large_counts, expected_internal_degrees):
    core = max(components(adj, set(adj)), key=len)
    assert len(core) == expected_n
    isolates = [v for v in core if len(adj[v] & core) == 3]
    assert len(isolates) == 1
    isolate = isolates[0]
    separator = sorted(adj[isolate] & core, key=repr)
    residual = components(adj, core - set(separator))
    assert sorted(map(len, residual)) == [1, expected_n - 4]
    assert {isolate} in residual
    large = next(part for part in residual if isolate not in part)
    rows = []
    for v in separator:
        large_neighbors = sorted(adj[v] & large, key=repr)
        internal_neighbors = sorted((adj[v] & set(separator)), key=repr)
        assert isolate in adj[v]
        assert len(large_neighbors) + len(internal_neighbors) + 1 == len(adj[v] & core)
        rows.append((repr(v), len(large_neighbors), len(internal_neighbors),
                     [repr(x) for x in large_neighbors],
                     [repr(x) for x in internal_neighbors]))
    assert [r[1] for r in rows] == expected_large_counts, (label, rows)
    assert [r[2] for r in rows] == expected_internal_degrees, (label, rows)
    assert sum(r[2] for r in rows) % 2 == 0
    print(label, "labeled_separator_incidence_rows", rows)
    print(label, "large_component_incidence_total", sum(r[1] for r in rows))
    print(label, "internal_separator_degree_sum", sum(r[2] for r in rows))
    print(label, "AH.689 PASS")

audit("transported", base["gt"], 10, [6, 6, 6], [1, 1, 0])
audit("standard", base["gs"], 23, [10, 12, 16], [2, 2, 2])
print("Scope: labeled incidence structure in finite adjacency graphs only; no topological conclusion.")
