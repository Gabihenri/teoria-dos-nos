#!/usr/bin/env python3
"""AH.7.690-C15: pairwise overlap of separator neighborhoods in the large component."""
import runpy
from itertools import combinations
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

def audit(label, adj, n, expected_counts):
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
    counts = [len(x) for x in neighborhoods]
    assert counts == expected_counts
    rows = []
    for (i, a), (j, b) in combinations(enumerate(neighborhoods), 2):
        inter = a & b
        union = a | b
        assert len(inter) <= min(len(a), len(b))
        assert len(union) == len(a) + len(b) - len(inter)
        rows.append((i, j, len(inter), len(union), sorted(map(repr, inter))))
    print(label, "neighborhood_sizes", counts)
    print(label, "pairwise_overlap_rows", rows)
    print(label, "pairwise_intersection_sum", sum(x[2] for x in rows))
    print(label, "union_all_separator_neighborhoods", len(set.union(*neighborhoods)))
    print(label, "AH.690 PASS")

audit("transported", base["gt"], 10, [6, 6, 6])
audit("standard", base["gs"], 23, [10, 12, 16])
print("Scope: pairwise set overlaps in finite adjacency graphs only; no topological conclusion.")
