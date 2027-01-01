#!/usr/bin/env python3
"""AH.7.691-C15: multiplicity profile of separator incidence on the large component."""
import runpy
from collections import Counter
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

def audit(label, adj, n, expected_union, expected_total):
    core = max(components(adj, set(adj)), key=len)
    assert len(core) == n
    candidates = [v for v in core if len(adj[v] & core) == 3]
    assert len(candidates) == 1
    isolate = candidates[0]
    sep = sorted(adj[isolate] & core, key=repr)
    residual = components(adj, core - set(sep))
    assert sorted(map(len, residual)) == [1, n - 4]
    large = next(c for c in residual if isolate not in c)
    neighborhoods = [adj[v] & large for v in sep]
    multiplicity = Counter()
    labels = {}
    for x in large:
        k = sum(x in N for N in neighborhoods)
        multiplicity[k] += 1
        labels[repr(x)] = k
    profile = {k: multiplicity.get(k, 0) for k in (0, 1, 2, 3)}
    triple = set.intersection(*neighborhoods)
    union = set.union(*neighborhoods)
    assert len(union) == expected_union
    assert sum(len(N) for N in neighborhoods) == expected_total
    assert sum(k * profile[k] for k in profile) == expected_total
    assert profile[0] == len(large) - expected_union
    assert len(triple) == profile[3]
    print(label, "multiplicity_profile_(0,1,2,3)", profile)
    print(label, "triple_intersection_size", len(triple))
    print(label, "triple_intersection_vertices", sorted(map(repr, triple)))
    print(label, "union_size", len(union), "total_incidences", expected_total)
    print(label, "AH.691 PASS")

audit("transported", base["gt"], 10, 6, 18)
audit("standard", base["gs"], 23, 19, 38)
print("Scope: multiplicity of finite graph incidences only; no topological conclusion.")
