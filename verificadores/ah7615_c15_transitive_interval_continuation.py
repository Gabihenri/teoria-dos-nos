#!/usr/bin/env python3
"""AH.7.615-C15: transitive closure of interval-contact continuation."""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
components_mod = runpy.run_path(str(ROOT / "verificadores/ah7610_c15_maximal_interval_components.py"))
MODELS = components_mod["MODELS"]
build_support_classes = components_mod["build_support_classes"]
align = components_mod["align"]
dot = components_mod["dot"]
merge_intervals = components_mod["merge_intervals"]


def interval(p, q, d):
    dd = dot(d, d)
    return tuple(sorted((dot(p, d) / dd, dot(q, d) / dd)))


def aligned_intervals(group):
    rp, _, d, _ = group[0]
    result = []
    for p, q, direction, I in group:
        assert direction == d
        found = align(rp, p, d)
        assert found is not None
        z, _ = found
        shift = dot(z, d) / dot(d, d)
        result.append((I[0] + shift, I[1] + shift))
    return result


def dsu_components(intervals):
    n = len(intervals)
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        x, y = find(x), find(y)
        if x != y:
            parent[y] = x

    contacts = 0
    for i in range(n):
        lo_i, hi_i = intervals[i]
        for j in range(i + 1, n):
            lo_j, hi_j = intervals[j]
            if max(lo_i, lo_j) <= min(hi_i, hi_j):
                contacts += 1
                union(i, j)

    blocks = {}
    for i, (lo, hi) in enumerate(intervals):
        blocks.setdefault(find(i), []).append((lo, hi))
    graph_unions = sorted((min(lo for lo, hi in block),
                           max(hi for lo, hi in block))
                          for block in blocks.values())
    return graph_unions, contacts, len(blocks)


def main():
    total_groups = 0
    total_contacts = 0
    total_components = 0
    for name, (H, a) in MODELS.items():
        segments, groups = build_support_classes(H)
        model_contacts = 0
        model_components = 0
        for group in groups:
            intervals = aligned_intervals(group)
            merged, gaps = merge_intervals(intervals)
            graph_unions, contacts, graph_count = dsu_components(intervals)
            assert graph_unions == merged, (
                name, "contact-graph components disagree with interval union",
                graph_unions, merged
            )
            assert graph_count == len(merged)
            # Distinct graph components must be separated by a strictly positive gap.
            assert all(merged[i][1] < merged[i + 1][0]
                       for i in range(len(merged) - 1))
            model_contacts += contacts
            model_components += graph_count
        total_groups += len(groups)
        total_contacts += model_contacts
        total_components += model_components
        print(
            f"{name}: {len(segments)} segments; {len(groups)} support classes; "
            f"{model_contacts} interval-contact graph edges; "
            f"{model_components} connected components."
        )

    print(
        f"PASS: {total_groups} support classes; {total_contacts} pairwise contacts; "
        f"{total_components} graph components."
    )
    print("PASS: transitive closure of exact interval contact agrees with maximal finite interval unions.")
    print("Scope: finite translated-support interval families only; no global torus-edge or CW-completeness claim.")


if __name__ == "__main__":
    main()
