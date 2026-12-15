#!/usr/bin/env python3
"""Stage 502: independent graph-component audit of the Borromean Jones polynomial."""
from __future__ import annotations
from collections import defaultdict
from itertools import product
import json
from pathlib import Path
import sympy as sp
from borromean_stage460_jones_state_sum import A, DELTA, bracket_closed_braid

ROOT = Path(__file__).resolve().parents[1]
Q = sp.symbols("q")
BRAID = ((0, 1), (1, -1)) * 3
STRANDS = 3

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self, x, y):
        x, y = self.find(x), self.find(y)
        if x == y: return
        if self.rank[x] < self.rank[y]: x, y = y, x
        self.parent[y] = x
        if self.rank[x] == self.rank[y]: self.rank[x] += 1
    def count(self):
        return len({self.find(i) for i in range(len(self.parent))})

def state_components_dsu(strands, word, choices):
    m = len(word)
    uf = UnionFind((m + 1) * strands)
    for level, ((i, _sign), choice) in enumerate(zip(word, choices)):
        top, bottom = level * strands, (level + 1) * strands
        for k in range(strands):
            if k not in (i, i + 1): uf.union(top + k, bottom + k)
        if choice == "I":
            uf.union(top + i, bottom + i)
            uf.union(top + i + 1, bottom + i + 1)
        elif choice == "E":
            uf.union(top + i, top + i + 1)
            uf.union(bottom + i, bottom + i + 1)
        else: raise ValueError(choice)
    for k in range(strands): uf.union(k, m * strands + k)
    return uf.count()

def state_components_dfs(strands, word, choices):
    m = len(word)
    adjacency = [[] for _ in range((m + 1) * strands)]
    def edge(u, v):
        adjacency[u].append(v); adjacency[v].append(u)
    for level, ((i, _sign), choice) in enumerate(zip(word, choices)):
        top, bottom = level * strands, (level + 1) * strands
        for k in range(strands):
            if k not in (i, i + 1): edge(top + k, bottom + k)
        if choice == "I":
            edge(top + i, bottom + i); edge(top + i + 1, bottom + i + 1)
        elif choice == "E":
            edge(top + i, top + i + 1); edge(bottom + i, bottom + i + 1)
        else: raise ValueError(choice)
    for k in range(strands): edge(k, m * strands + k)
    assert all(len(neighbors) == 2 for neighbors in adjacency)
    seen, components = set(), 0
    for start in range(len(adjacency)):
        if start in seen: continue
        components += 1; stack = [start]; seen.add(start)
        while stack:
            node = stack.pop()
            for neighbor in adjacency[node]:
                if neighbor not in seen:
                    seen.add(neighbor); stack.append(neighbor)
    return components

def crossing_weight(sign, smoothing):
    if smoothing == "I": return A if sign == 1 else A**-1
    if smoothing == "E": return A**-1 if sign == 1 else A
    raise ValueError(smoothing)

def independent_bracket(strands, word):
    total = sp.Integer(0)
    histogram = defaultdict(int)
    compared = 0
    for choices in product(("I", "E"), repeat=len(word)):
        dsu = state_components_dsu(strands, word, choices)
        dfs = state_components_dfs(strands, word, choices)
        assert dsu == dfs, (choices, dsu, dfs)
        histogram[dsu] += 1
        coeff = sp.prod(crossing_weight(sign, smoothing)
                        for (_generator, sign), smoothing in zip(word, choices))
        total += coeff * DELTA**(dsu - 1)
        compared += 1
    return sp.factor(total), dict(sorted(histogram.items())), compared

def closure_component_data(strands, word):
    labels = list(range(strands))
    signed = defaultdict(int)
    for generator, sign in word:
        pair = tuple(sorted((labels[generator], labels[generator + 1])))
        signed[pair] += sign
        labels[generator], labels[generator + 1] = labels[generator + 1], labels[generator]
    visited, cycles = set(), 0
    for start in range(strands):
        if start in visited: continue
        cycles += 1; current = start
        while current not in visited:
            visited.add(current); current = labels[current]
    linking = {f"{i+1}-{j+1}": signed[(i, j)] // 2
               for i in range(strands) for j in range(i + 1, strands)}
    assert all(signed[(i, j)] % 2 == 0
               for i in range(strands) for j in range(i + 1, strands))
    return cycles, labels, dict(signed), linking

def main():
    bracket, histogram, states = independent_bracket(STRANDS, BRAID)
    prior = bracket_closed_braid(STRANDS, BRAID)
    assert sp.factor(bracket - prior) == 0
    writhe = sum(sign for _generator, sign in BRAID)
    jones = sp.expand(((-A**3)**(-writhe) * bracket).subs(A, Q**sp.Rational(-1, 4)))
    components, permutation, signed, linking = closure_component_data(STRANDS, BRAID)
    assert components == 3 and permutation == [0, 1, 2]
    assert linking == {"1-2": 0, "1-3": 0, "2-3": 0} and writhe == 0
    assert states == 64 and histogram == {1: 16, 2: 30, 3: 16, 4: 2}
    expected = -Q**3 + 3*Q**2 - 2*Q + 4 - 2*Q**-1 + 3*Q**-2 - Q**-3
    assert sp.expand(jones - expected) == 0
    mirror = tuple((i, -sign) for i, sign in BRAID)
    mirror_bracket, _, mirror_states = independent_bracket(STRANDS, mirror)
    mirror_writhe = sum(sign for _i, sign in mirror)
    mirror_jones = sp.expand(((-A**3)**(-mirror_writhe) * mirror_bracket)
                             .subs(A, Q**sp.Rational(-1, 4)))
    assert mirror_states == states
    assert sp.expand(mirror_jones - jones.subs(Q, Q**-1)) == 0
    assert sp.expand(mirror_jones - jones) == 0
    checks = {
        "all_64_states_DSU_equal_DFS": states == 64,
        "independent_bracket_equals_stage460": sp.factor(bracket - prior) == 0,
        "closure_has_three_components": components == 3,
        "closure_permutation_identity": permutation == [0, 1, 2],
        "all_pairwise_linking_numbers_zero": all(v == 0 for v in linking.values()),
        "writhe_zero": writhe == 0,
        "exact_Borromean_Jones_polynomial": sp.expand(jones - expected) == 0,
        "mirror_substitution": sp.expand(mirror_jones - jones.subs(Q, Q**-1)) == 0,
        "mirror_polynomial_equal": sp.expand(mirror_jones - jones) == 0,
    }
    assert all(checks.values())
    payload = {
        "stage": 502, "status": "exact_borromean_jones_audit_passed",
        "braid": "(sigma_1 sigma_2^(-1))^3",
        "closure": {"component_count": components, "permutation": permutation,
                    "signed_crossing_sums_by_component_pair": {str(k): v for k, v in signed.items()},
                    "pairwise_linking_numbers": linking, "writhe": writhe},
        "bracket": str(bracket), "state_count": states,
        "state_circle_count_histogram": histogram,
        "jones_variable": "q=A^(-4)", "jones_polynomial": str(jones),
        "mirror_jones_polynomial": str(mirror_jones), "checks": checks,
        "method": ["Disjoint-set union connectivity", "Independent degree-two graph traversal",
                   "Exact symbolic comparison with Stage 460 state-sum implementation",
                   "Permutation-cycle closure component and strand-label crossing audit"],
        "limitations": ["The calculation certifies the stated braid presentation and conventions.",
                        "Jones is not a complete link invariant and does not identify arbitrary links.",
                        "The Borromean identification is inherited from the separate Stage 497 audit.",
                        "The state sum is exponential in the six crossings; no novelty or priority claim."],
        "verifier": "scripts/borromean_stage502_borromean_jones_audit.py"}
    target = ROOT / "certificados/borromean_stage502_borromean_jones.json"
    target.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    for name, passed in checks.items(): print(f"{name}: {'PASS' if passed else 'FAIL'}")
    print("Stage 502: PASS")
    print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))

if __name__ == "__main__": main()
