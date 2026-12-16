#!/usr/bin/env python3
"""Exhaustive oracle for the length-three walk-to-simple-path identity.

For a bipartite adjacency matrix A (rows x columns),
(A A^T A)[r,c] counts length-three walks r-c. If (r,c) is an
edge, exactly deg(r)+deg(c)-1 walks repeat an endpoint; otherwise
every length-three walk is a simple path.
"""
from itertools import product
from random import Random


def matrix_path_counts(nr, nc, edges):
    rn = [set() for _ in range(nr)]
    cn = [set() for _ in range(nc)]
    for r, c in edges:
        rn[r].add(c)
        cn[c].add(r)
    out = [[0] * nc for _ in range(nr)]
    for r in range(nr):
        for c in range(nc):
            walks = sum(
                1
                for x in rn[r]
                for y in cn[x]
                if c in rn[y]
            )
            if (r, c) in edges:
                walks -= len(rn[r]) + len(cn[c]) - 1
            out[r][c] = walks
    return out


def direct_simple_path_counts(nr, nc, edges):
    rn = [set() for _ in range(nr)]
    cn = [set() for _ in range(nc)]
    for r, c in edges:
        rn[r].add(c)
        cn[c].add(r)
    out = [[0] * nc for _ in range(nr)]
    for r in range(nr):
        for x in rn[r]:
            for y in cn[x]:
                if y == r:
                    continue
                for c in rn[y]:
                    if c != x:
                        out[r][c] += 1
    return out


def check(nr, nc, edges):
    got = matrix_path_counts(nr, nc, edges)
    want = direct_simple_path_counts(nr, nc, edges)
    if got != want:
        raise AssertionError({"edges": sorted(edges), "formula": got, "direct": want})
    if any(v < 0 for row in got for v in row):
        raise AssertionError("negative simple-path multiplicity")


def main():
    # Exhaust all 2^16 bipartite graphs on 4+4 vertices.
    nr = nc = 4
    edge_slots = [(r, c) for r in range(nr) for c in range(nc)]
    for mask in range(1 << len(edge_slots)):
        edges = {edge_slots[i] for i in range(len(edge_slots)) if mask >> i & 1}
        check(nr, nc, edges)

    # Additional rectangular, larger sparse/dense random controls.
    rng = Random(5830310)
    random_cases = 0
    for nr, nc, density in [(3, 7, .15), (7, 3, .5), (5, 6, .8), (8, 9, .3)]:
        for _ in range(250):
            edges = {(r, c) for r in range(nr) for c in range(nc)
                     if rng.random() < density}
            check(nr, nc, edges)
            random_cases += 1

    print({
        "status": "passed",
        "exhaustive_4x4_graphs": 65536,
        "random_rectangular_graphs": random_cases,
        "identity": "simple_paths[r,c] = (A A^T A)[r,c] - A[r,c]*(deg(r)+deg(c)-1)",
        "seed": 5830310,
    })


if __name__ == "__main__":
    main()
