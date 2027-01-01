#!/usr/bin/env python3
"""AH.7.682-C15: exact vertex-connectivity audit of the nontrivial adjacency components."""
from itertools import combinations
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / 'verificadores/ah7676_c15_independent_cramer_adjacency_audit.py'))

def components(adj):
    unseen = set(adj)
    out = []
    while unseen:
        root = min(unseen, key=repr)
        stack = [root]
        comp = set()
        while stack:
            u = stack.pop()
            if u in comp:
                continue
            comp.add(u)
            stack.extend(adj[u] - comp)
        unseen -= comp
        out.append(comp)
    return sorted(out, key=len, reverse=True)

def connected_after_deletion(adj, comp, removed):
    remaining = comp - set(removed)
    if len(remaining) <= 1:
        return True
    root = next(iter(remaining))
    seen = {root}
    stack = [root]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v in remaining and v not in seen:
                seen.add(v)
                stack.append(v)
    return seen == remaining

def vertex_connectivity(adj, comp):
    ordered = sorted(comp, key=repr)
    for k in range(len(ordered)):
        cuts = []
        for removed in combinations(ordered, k):
            if not connected_after_deletion(adj, comp, removed):
                cuts.append(removed)
        if cuts:
            witness = cuts[0]
            assert len(witness) == k
            assert connected_after_deletion(adj, comp, witness) is False
            return k, len(cuts), witness
    raise AssertionError('no separating set found')

for label, adj, expected_n in [('transported', base['gt'], 48), ('standard', base['gs'], 31)]:
    comps = components(adj)
    assert len(comps) == (39 if label == 'transported' else 9)
    nontrivial = comps[0]
    assert len(nontrivial) == (10 if label == 'transported' else 23)
    k, count, witness = vertex_connectivity(adj, nontrivial)
    assert k >= 1
    print(label, 'total_vertices', len(adj), 'components', len(comps), 'nontrivial_component_vertices', len(nontrivial))
    print(label, 'vertex_connectivity_nontrivial_component', k)
    print(label, 'minimum_vertex_cut_count', count)
    print(label, 'one_minimum_cut_witness_size', len(witness))
    print(label, 'AH.682 PASS')
print('Scope: vertex connectivity of the nontrivial finite adjacency components only; no topological equivalence claim.')