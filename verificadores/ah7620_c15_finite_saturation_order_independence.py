#!/usr/bin/env python3
"""AH.7.620-C15: order-independence of finite interval saturation."""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
mod = runpy.run_path(str(ROOT / "verificadores/ah7610_c15_maximal_interval_components.py"))
MODELS = mod["MODELS"]
build_support_classes = mod["build_support_classes"]
align = mod["align"]
dot = mod["dot"]
merge_intervals = mod["merge_intervals"]


def aligned(group):
    anchor = group[0][0]
    d = group[0][2]
    result = []
    for edge_id, (p, q, direction, I) in enumerate(group):
        assert direction == d
        found = align(anchor, p, d)
        assert found is not None
        z, _ = found
        shift = dot(z, d) / dot(d, d)
        result.append((edge_id, I[0] + shift, I[1] + shift))
    return result


def partition(values):
    intervals = [(lo, hi) for _, lo, hi in values]
    components, gaps = merge_intervals(intervals)
    blocks = []
    for lo, hi in components:
        members = tuple(sorted(i for i, a, b in values if lo <= a and b <= hi))
        blocks.append((members, hi - lo))
    return tuple(sorted(blocks)), tuple(sorted(b - a for a, b in gaps))


def orderings(values):
    return {
        "enumeration": list(values),
        "reverse": list(reversed(values)),
        "shortest-first": sorted(values, key=lambda x: (x[2] - x[1], x[0])),
        "longest-first": sorted(values, key=lambda x: (-(x[2] - x[1]), x[0])),
        "left-endpoint": sorted(values, key=lambda x: (x[1], x[2], x[0])),
        "right-endpoint": sorted(values, key=lambda x: (x[2], x[1], x[0])),
    }


def incremental_signature(sequence):
    intervals = []
    snapshots = []
    for item in sequence:
        intervals.append((item[1], item[2]))
        comps, gaps = merge_intervals(intervals)
        snapshots.append((len(comps), tuple(sorted(b - a for a, b in comps)),
                          tuple(sorted(b - a for a, b in gaps))))
    return tuple(snapshots)


def main():
    total_classes = 0
    total_order_tests = 0
    total_prefixes = 0
    for name, (H, a) in MODELS.items():
        segments, groups = build_support_classes(H)
        model_orders = 0
        model_prefixes = 0
        for group_id, group in enumerate(groups):
            values = aligned(group)
            target = partition(values)
            for label, sequence in orderings(values).items():
                observed = partition(sequence)
                assert observed == target, (
                    name, group_id, label, "final partition depends on insertion order",
                    target, observed
                )
                # Every insertion history has the same terminal union, although intermediate
                # prefix component counts may differ.
                snapshots = incremental_signature(sequence)
                assert snapshots[-1] == (
                    len(target[0]),
                    tuple(sorted(length for _, length in target[0])),
                    target[1],
                )
                model_orders += 1
                model_prefixes += len(sequence)
        total_classes += len(groups)
        total_order_tests += model_orders
        total_prefixes += model_prefixes
        print(f"{name}: {len(segments)} segments; {len(groups)} support classes; {model_orders} order tests; {model_prefixes} cumulative prefix insertions.")
    print(f"PASS: {total_classes} support classes; {total_order_tests} order tests; {total_prefixes} prefix insertions.")
    print("PASS: final finite component partition and gap-length multiset are independent of insertion order.")
    print("Scope: order-independence for six deterministic orderings of the enumerated finite families; no claim of global completeness or saturation against unseen segments.")


if __name__ == "__main__":
    main()
