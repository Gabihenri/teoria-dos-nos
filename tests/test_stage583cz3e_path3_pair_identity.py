#!/usr/bin/env python3
"""Exhaustive oracle for the 3-path-pair decomposition of simple 8-cycles."""
from itertools import combinations
from random import Random


def brute_cycles_8(rows, cols, edges):
    adj = {("r", r): set() for r in rows}
    adj.update({("c", c): set() for c in cols})
    for r, c in edges:
        adj[("r", r)].add(("c", c))
        adj[("c", c)].add(("r", r))
    found = set()

    def canonical(cycle):
        variants = []
        n = len(cycle)
        for seq in (cycle, tuple(reversed(cycle))):
            for k in range(n):
                variants.append(seq[k:] + seq[:k])
        return min(variants)

    def walk(start, current, path):
        if len(path) == 8:
            if start in adj[current]:
                found.add(canonical(tuple(path)))
            return
        for nxt in adj[current]:
            if nxt == start or nxt in path:
                continue
            walk(start, nxt, path + [nxt])

    for start in adj:
        if start[0] != "r":
            continue
        walk(start, start, [start])
    return len(found)


def path_pair_formula(rows, cols, edges):
    edge_set = set(edges)
    row_neighbors = {r: set() for r in rows}
    col_neighbors = {c: set() for c in cols}
    for r, c in edge_set:
        row_neighbors[r].add(c)
        col_neighbors[c].add(r)

    # Each undirected 3-path is oriented uniquely from its column endpoint
    # to its row endpoint: c0-r_mid-c_mid-r0.
    paths = []
    for c0 in cols:
        for r_mid in col_neighbors[c0]:
            for c_mid in row_neighbors[r_mid] - {c0}:
                for r0 in col_neighbors[c_mid] - {r_mid}:
                    paths.append((c0, r0, r_mid, c_mid))

    valid_pairs = 0
    for i, p in enumerate(paths):
        c1, r1, rm1, cm1 = p
        p_vertices = {("c", c1), ("r", r1), ("r", rm1), ("c", cm1)}
        for q in paths[i + 1:]:
            c2, r2, rm2, cm2 = q
            q_vertices = {("c", c2), ("r", r2), ("r", rm2), ("c", cm2)}
            if p_vertices & q_vertices:
                continue
            if (r2, c1) in edge_set and (r1, c2) in edge_set:
                valid_pairs += 1
    if valid_pairs % 4:
        raise AssertionError(f"pair count {valid_pairs} is not divisible by 4")
    return valid_pairs // 4, len(paths), valid_pairs


def check(rows, cols, edges):
    exact = brute_cycles_8(rows, cols, edges)
    via_paths, path_count, decompositions = path_pair_formula(rows, cols, edges)
    if exact != via_paths:
        raise AssertionError({
            "edges": sorted(edges),
            "brute_cycles": exact,
            "path_pair_cycles": via_paths,
            "paths": path_count,
            "valid_decompositions": decompositions,
        })
    return exact, path_count, decompositions


def main():
    rows = tuple(range(4))
    cols = tuple(range(4))
    complete = {(r, c) for r in rows for c in cols}
    result = check(rows, cols, complete)
    assert result[0] == 72, result

    rng = Random(5830305)
    cases = 0
    cycles_total = 0
    paths_total = 0
    decompositions_total = 0
    for _ in range(1000):
        p_num, q_num = rng.randrange(1, 17), rng.randrange(1, 17)
        es = {(r, c) for r in rows for c in cols if rng.random() < p_num / 16}
        got = check(rows, cols, es)
        cases += 1
        cycles_total += got[0]
        paths_total += got[1]
        decompositions_total += got[2]

    print({
        "status": "passed",
        "complete_K4_4_cycles": result[0],
        "random_graphs_checked": cases,
        "random_graph_cycles_total": cycles_total,
        "random_graph_3paths_total": paths_total,
        "random_graph_valid_decompositions_total": decompositions_total,
        "identity": "number of valid unordered pairs of vertex-disjoint 3-edge paths with both cross edges present = 4 * number of simple 8-cycles",
        "seed": 5830305,
    })


if __name__ == "__main__":
    main()
