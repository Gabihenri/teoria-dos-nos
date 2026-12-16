#!/usr/bin/env python3
"""Stage 583-CZ.3-Q: F5 alternating holonomy of edge-labelled bipartite C8 cycles.

A cycle C0-R0-C1-R1-C2-R2-C3-R3-C0 has holonomy
  h = (a[R0,C0] a[R1,C1] a[R2,C2] a[R3,C3]) /
      (a[R0,C1] a[R1,C2] a[R2,C3] a[R3,C0]) in F5*.
Reversing orientation replaces h by h^-1. Diagonal row/column rescaling
leaves h unchanged, so the unoriented class is {1,4} or {2,3}.
"""
from __future__ import annotations
import itertools
import json
import random
import sys

P = 5
NONZERO = (1, 2, 3, 4)

def inv(x: int) -> int:
    if x % P == 0:
        raise ValueError("zero has no inverse in F5")
    return pow(x, P - 2, P)

def cycles4(mat: list[list[int]]):
    nr, nc = len(mat), len(mat[0])
    seen = set()
    for rows in itertools.combinations(range(nr), 4):
        for cols in itertools.combinations(range(nc), 4):
            c0 = cols[0]
            for tail in itertools.permutations(cols[1:]):
                cs = (c0,) + tail
                for rs in itertools.permutations(rows):
                    edges = tuple(edge for i in range(4) for edge in (
                        (rs[i], cs[i]), (rs[i], cs[(i + 1) % 4])
                    ))
                    key = frozenset(edges)
                    if key in seen:
                        continue
                    if all(mat[r][c] for r, c in edges):
                        seen.add(key)
                        yield edges

def holonomy(mat, edges):
    weights = [mat[r][c] for r, c in edges]
    numerator = 1
    denominator = 1
    for i, w in enumerate(weights):
        if i % 2 == 0:
            numerator = numerator * w % P
        else:
            denominator = denominator * w % P
    return numerator * inv(denominator) % P

def unoriented_class(h: int) -> int:
    return 1 if h in (1, 4) else 2

def check_cycle(mat, edges):
    h = holonomy(mat, edges)
    values = []
    weights = [mat[r][c] for r, c in edges]
    for shift in range(4):
        num = den = 1
        for k in range(8):
            if k % 2 == 0:
                num = num * weights[(shift + k) % 8] % P
            else:
                den = den * weights[(shift + k) % 8] % P
        values.append(num * inv(den) % P)
    expected = {h, inv(h)}
    assert set(values) == expected, (h, values)
    assert values.count(h) == (4 if h == inv(h) else 2)
    if h != inv(h):
        assert values.count(inv(h)) == 2
    return h

def rescale(mat, row_scales, col_scales):
    return [[(mat[r][c] * row_scales[r] * col_scales[c]) % P
             for c in range(len(mat[0]))] for r in range(len(mat))]

def verify_matrix(mat):
    classes = {1: 0, 2: 0}
    count = 0
    for edges in cycles4(mat):
        h = check_cycle(mat, edges)
        classes[unoriented_class(h)] += 1
        count += 1
    return count, classes

def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: verify_stage583cz3q_f5_c8_holonomy.py OUTPUT.json")
    exhaustive_graphs = 0
    exhaustive_cycles = 0
    exhaustive_classes = {1: 0, 2: 0}
    # Exhaust all 2^16 supports on K4,4, assigning deterministic nonzero F5 labels.
    for mask in range(1 << 16):
        mat = [[0] * 4 for _ in range(4)]
        for r in range(4):
            for c in range(4):
                bit = 1 << (4 * r + c)
                if mask & bit:
                    mat[r][c] = 1 + ((mask * 17 + r * 7 + c * 3) % 4)
        n, cls = verify_matrix(mat)
        exhaustive_graphs += 1
        exhaustive_cycles += n
        exhaustive_classes[1] += cls[1]
        exhaustive_classes[2] += cls[2]
        # Gauge invariance checked on every present-edge cycle for deterministic scales.
        if n:
            rs = [1 + ((mask + 2 * r) % 4) for r in range(4)]
            cs = [1 + ((mask + 3 * c + 1) % 4) for c in range(4)]
            scaled = rescale(mat, rs, cs)
            original = {frozenset(e): unoriented_class(holonomy(mat, e))
                        for e in cycles4(mat)}
            transformed = {frozenset(e): unoriented_class(holonomy(scaled, e))
                           for e in cycles4(scaled)}
            assert original == transformed
    rng = random.Random(58303017)
    random_matrices = 1000
    random_cycles = 0
    random_classes = {1: 0, 2: 0}
    for _ in range(random_matrices):
        nr, nc = rng.choice((5, 6)), rng.choice((5, 7))
        mat = [[(rng.randrange(1, 5) if rng.random() < 0.68 else 0)
                for _ in range(nc)] for _ in range(nr)]
        n, cls = verify_matrix(mat)
        random_cycles += n
        random_classes[1] += cls[1]
        random_classes[2] += cls[2]
        rs = [rng.randrange(1, 5) for _ in range(nr)]
        cs = [rng.randrange(1, 5) for _ in range(nc)]
        scaled = rescale(mat, rs, cs)
        before = {frozenset(e): unoriented_class(holonomy(mat, e))
                  for e in cycles4(mat)}
        after = {frozenset(e): unoriented_class(holonomy(scaled, e))
                 for e in cycles4(scaled)}
        assert before == after
    result = {
        "stage": "583-CZ.3-Q-F5-C8-alternating-holonomy",
        "status": "passed",
        "field": "F5",
        "unoriented_holonomy_classes": {"{1,4}": 1, "{2,3}": 2},
        "exhaustive_K4_4_supports": exhaustive_graphs,
        "exhaustive_K4_4_cycles_checked": exhaustive_cycles,
        "exhaustive_K4_4_class_counts": {
            "{1,4}": exhaustive_classes[1], "{2,3}": exhaustive_classes[2]},
        "random_rectangular_weighted_matrices": random_matrices,
        "random_rectangular_cycles_checked": random_cycles,
        "random_rectangular_class_counts": {
            "{1,4}": random_classes[1], "{2,3}": random_classes[2]},
        "checks": [
            "four path-pair decompositions of each C8 yield h,h^-1,h,h^-1 up to cyclic shift",
            "unoriented class invariant under diagonal row/column scaling over F5",
            "all edge labels are nonzero elements of F5"
        ],
        "scope": "Algebraic validation on exhaustive K4,4 supports with deterministic labels and random weighted rectangular matrices; not yet computed on the full 1,629,156 by 791,676 source matrix and not a topological invariant claim."
    }
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        json.dump(result, f, sort_keys=True, indent=2)
        f.write("\\n")
    print(json.dumps(result, sort_keys=True))

if __name__ == "__main__":
    main()
