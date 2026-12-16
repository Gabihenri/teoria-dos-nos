#!/usr/bin/env python3
"""Exhaustive validation of endpoint-excluded inclusion-exclusion for C8 decompositions."""
from itertools import combinations
from random import Random


def enumerate_grouped(rows, cols, edges):
    rn = [set() for _ in rows]
    cn = [set() for _ in cols]
    for r, c in edges:
        rn[r].add(c)
        cn[c].add(r)
    grouped = {}
    for c in cols:
        for rm in cn[c]:
            for cm in rn[rm]:
                if cm == c:
                    continue
                for r in cn[cm]:
                    if r == rm:
                        continue
                    grouped.setdefault((c, r), []).append((rm, cm))
    return rn, cn, grouped


def inclusion_exclusion(rows, cols, edges):
    edge_set = set(edges)
    rn, cn, grouped = enumerate_grouped(rows, cols, edge_set)
    keys = sorted(grouped)
    total = 0
    for i, (c1, r1) in enumerate(keys):
        for c2, r2 in keys[i + 1:]:
            if c1 == c2 or r1 == r2:
                continue
            if (r1, c2) not in edge_set or (r2, c1) not in edge_set:
                continue
            p = [(x, y) for x, y in grouped[(c1, r1)]
                 if x != r2 and y != c2]
            q = [(x, y) for x, y in grouped[(c2, r2)]
                 if x != r1 and y != c1]
            pr = {}
            pc = {}
            prc = {}
            qr = {}
            qc = {}
            qrc = {}
            for x, y in p:
                pr[x] = pr.get(x, 0) + 1
                pc[y] = pc.get(y, 0) + 1
                prc[(x, y)] = prc.get((x, y), 0) + 1
            for x, y in q:
                qr[x] = qr.get(x, 0) + 1
                qc[y] = qc.get(y, 0) + 1
                qrc[(x, y)] = qrc.get((x, y), 0) + 1
            shared_rows = sum(n * qr.get(x, 0) for x, n in pr.items())
            shared_cols = sum(n * qc.get(y, 0) for y, n in pc.items())
            shared_both = sum(n * qrc.get(pair, 0)
                              for pair, n in prc.items())
            total += len(p) * len(q) - shared_rows - shared_cols + shared_both
    return total, grouped, edge_set


def brute(rows, cols, grouped, edge_set):
    paths = [(key, pair) for key, values in grouped.items() for pair in values]
    total = 0
    for i, ((c1, r1), (x1, y1)) in enumerate(paths):
        for (c2, r2), (x2, y2) in paths[i + 1:]:
            if c1 == c2 or r1 == r2:
                continue
            if (r1, c2) not in edge_set or (r2, c1) not in edge_set:
                continue
            if len({c1, c2, y1, y2}) < 4:
                continue
            if len({r1, r2, x1, x2}) < 4:
                continue
            total += 1
    return total


def check(nr, nc, edges):
    rows, cols = range(nr), range(nc)
    fast, grouped, edge_set = inclusion_exclusion(rows, cols, edges)
    exact = brute(rows, cols, grouped, edge_set)
    if fast != exact:
        raise AssertionError({"shape": (nr, nc), "edges": sorted(edges),
                              "inclusion_exclusion": fast, "brute": exact})
    if fast % 4:
        raise AssertionError("decomposition count must be divisible by four")
    return fast


def main():
    nr = nc = 4
    slots = [(r, c) for r in range(nr) for c in range(nc)]
    exhaustive_total = 0
    for mask in range(1 << len(slots)):
        edges = {slots[i] for i in range(len(slots)) if mask >> i & 1}
        exhaustive_total += check(nr, nc, edges)

    rng = Random(5830312)
    random_total = 0
    random_cases = 0
    for nr, nc, density in [(3, 7, .2), (7, 3, .45), (5, 6, .7)]:
        for _ in range(300):
            edges = {(r, c) for r in range(nr) for c in range(nc)
                     if rng.random() < density}
            random_total += check(nr, nc, edges)
            random_cases += 1

    print({
        "status": "passed",
        "exhaustive_bipartite_4x4_graphs": 65536,
        "random_rectangular_graphs": random_cases,
        "exhaustive_valid_decompositions_sum": exhaustive_total,
        "random_valid_decompositions_sum": random_total,
        "identity": "endpoint exclusion followed by row/column/both inclusion-exclusion equals direct vertex-disjoint path-pair enumeration",
        "seed": 5830312,
    })


if __name__ == "__main__":
    main()
