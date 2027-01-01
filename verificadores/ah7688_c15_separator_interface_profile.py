#!/usr/bin/env python3
"""AH.7.688-C15: exact degree and interface profile of the minimum separator."""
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

def audit(label, adj, expected_n, expected_degrees, expected_large_incidence, expected_internal_edges):
    core = max(components(adj, set(adj)), key=len)
    assert len(core) == expected_n
    candidates = [u for u in core if len(adj[u] & core) == 3]
    assert len(candidates) == 1
    isolate = candidates[0]
    separator = adj[isolate] & core
    assert len(separator) == 3
    residual = components(adj, core - separator)
    assert sorted(map(len, residual)) == [1, expected_n - 4]
    large = next(p for p in residual if isolate not in p)
    assert any(p == {isolate} for p in residual)
    profiles = []
    for u in sorted(separator, key=repr):
        total_degree = len(adj[u] & core)
        large_incidence = len(adj[u] & large)
        internal_degree = len((adj[u] & core) & separator)
        assert isolate in adj[u]
        assert total_degree == large_incidence + internal_degree + 1
        profiles.append((total_degree, large_incidence, internal_degree))
    degrees = sorted(row[0] for row in profiles)
    incidence = sorted(row[1] for row in profiles)
    internal_edges = sum(row[2] for row in profiles) // 2
    assert sum(row[2] for row in profiles) % 2 == 0
    assert degrees == sorted(expected_degrees), (label, degrees)
    assert incidence == sorted(expected_large_incidence), (label, incidence)
    assert internal_edges == expected_internal_edges
    assert all((adj[u] & core) <= ({isolate} | large | separator) for u in separator)
    print(label, "separator_degrees", degrees)
    print(label, "separator_to_large_component_profile", incidence)
    print(label, "separator_internal_edges", internal_edges)
    print(label, "per_vertex_(total,large,internal)_degree_profile", profiles)
    print(label, "degree_identity_verified", True)
    print(label, "AH.688 PASS")

audit("transported", base["gt"], 10, [7, 8, 8], [6, 6, 6], 1)
audit("standard", base["gs"], 23, [13, 15, 19], [10, 12, 16], 3)
print("Scope: exact local degree/interface profile in finite adjacency graphs only; no topological conclusion.")
