#!/usr/bin/env python3
"""Small-graph test of inclusion-exclusion aggregation by path endpoints."""
from collections import Counter, defaultdict
from random import Random


def enumerate_paths(rows, cols, edges):
    edge_set = set(edges)
    rn = {r: set() for r in rows}
    cn = {c: set() for c in cols}
    for r, c in edge_set:
        rn[r].add(c)
        cn[c].add(r)
    grouped = defaultdict(list)
    for c0 in cols:
        for rm in cn[c0]:
            for cm in rn[rm] - {c0}:
                for r0 in cn[cm] - {rm}:
                    grouped[(c0, r0)].append((rm, cm))
    return grouped, edge_set


def aggregate_pair_count(rows, cols, edges):
    grouped, edge_set = enumerate_paths(rows, cols, edges)
    endpoint_pairs = sorted(grouped)
    total = 0
    for i, (c1, r1) in enumerate(endpoint_pairs):
        p_paths = grouped[(c1, r1)]
        for c2, r2 in endpoint_pairs[i + 1:]:
            if c1 == c2 or r1 == r2:
                continue
            if (r2, c1) not in edge_set or (r1, c2) not in edge_set:
                continue

            # Exclude internal vertices that are endpoints of the other path.
            p = [(rm, cm) for rm, cm in p_paths if rm != r2 and cm != c2]
            q = [(rm, cm) for rm, cm in grouped[(c2, r2)] if rm != r1 and cm != c1]
            if not p or not q:
                continue

            pr, pc, prc = Counter(), Counter(), Counter()
            qr, qc, qrc = Counter(), Counter(), Counter()
            for rm, cm in p:
                pr[rm] += 1
                pc[cm] += 1
                prc[(rm, cm)] += 1
            for rm, cm in q:
                qr[rm] += 1
                qc[cm] += 1
                qrc[(rm, cm)] += 1

            # Inclusion-exclusion: remove shared internal row OR column,
            # then add back pairs sharing both (counted in both intersections).
            shared_rows = sum(n * qr[x] for x, n in pr.items())
            shared_cols = sum(n * qc[x] for x, n in pc.items())
            shared_both = sum(n * qrc[x] for x, n in prc.items())
            total += len(p) * len(q) - shared_rows - shared_cols + shared_both
    return total, sum(map(len, grouped.values())), len(grouped)


def brute_decompositions(rows, cols, edges):
    grouped, edge_set = enumerate_paths(rows, cols, edges)
    paths = [(key, internal) for key, values in grouped.items() for internal in values]
    valid = 0
    for i, ((c1, r1), (rm1, cm1)) in enumerate(paths):
        pverts = {("c", c1), ("r", r1), ("r", rm1), ("c", cm1)}
        for (c2, r2), (rm2, cm2) in paths[i + 1:]:
            if c1 == c2 or r1 == r2:
                continue
            qverts = {("c", c2), ("r", r2), ("r", rm2), ("c", cm2)}
            if pverts & qverts:
                continue
            if (r2, c1) in edge_set and (r1, c2) in edge_set:
                valid += 1
    return valid


def main():
    rows = tuple(range(4))
    cols = tuple(range(4))
    complete = {(r, c) for r in rows for c in cols}
    rng = Random(5830306)
    cases = 0
    decompositions = 0
    paths = 0
    endpoint_pairs = 0
    for edges in [complete] + [
        {(r, c) for r in rows for c in cols if rng.random() < rng.randrange(1, 17) / 16}
        for _ in range(1000)
    ]:
        fast, path_count, pair_count = aggregate_pair_count(rows, cols, edges)
        exact = brute_decompositions(rows, cols, edges)
        if fast != exact:
            raise AssertionError({
                "edges": sorted(edges), "aggregated": fast, "brute": exact
            })
        if fast % 4:
            raise AssertionError("decomposition total not divisible by four")
        cases += 1
        decompositions += fast
        paths += path_count
        endpoint_pairs += pair_count
    print({
        "status": "passed",
        "graphs_checked": cases,
        "valid_decompositions_total": decompositions,
        "simple_3paths_total": paths,
        "distinct_endpoint_pairs_total": endpoint_pairs,
        "identity": "disjoint path pairs = |P'||Q'| - shared-internal-row - shared-internal-column + shared-both",
        "seed": 5830306,
    })


if __name__ == "__main__":
    main()
