#!/usr/bin/env python3
"""AH.7.616-C15: invariance of finite interval components under support representatives."""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
components_mod = runpy.run_path(str(ROOT / "verificadores/ah7610_c15_maximal_interval_components.py"))
MODELS = components_mod["MODELS"]
build_support_classes = components_mod["build_support_classes"]
align = components_mod["align"]
dot = components_mod["dot"]
merge_intervals = components_mod["merge_intervals"]


def aligned_for_anchor(group, anchor_index, extra_multiple=0):
    anchor = group[anchor_index][0]
    d = group[anchor_index][2]
    lifted = []
    for p, q, direction, I in group:
        assert direction == d
        found = align(anchor, p, d)
        assert found is not None, ("support class failed to align to alternate anchor", anchor_index, p)
        z, _ = found
        # z -> z + k*d is an equivalent integer translation representative.
        z = tuple(z[i] + extra_multiple * d[i] for i in range(4))
        shift = dot(z, d) / dot(d, d)
        lifted.append((I[0] + shift, I[1] + shift))
    return lifted


def overlap_partition(intervals):
    parent = list(range(len(intervals)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a

    for i, (lo, hi) in enumerate(intervals):
        for j in range(i + 1, len(intervals)):
            lo2, hi2 = intervals[j]
            if max(lo, lo2) <= min(hi, hi2):
                union(i, j)
    blocks = {}
    for i in range(len(intervals)):
        blocks.setdefault(find(i), []).append(i)
    return sorted(tuple(sorted(block)) for block in blocks.values())


def normalized_components(intervals):
    merged, gaps = merge_intervals(intervals)
    origin = merged[0][0]
    normalized = tuple((lo - origin, hi - origin) for lo, hi in merged)
    normalized_gaps = tuple((lo - origin, hi - origin) for lo, hi in gaps)
    return normalized, normalized_gaps


def main():
    total_classes = 0
    total_anchor_tests = 0
    total_shift_tests = 0
    for name, (H, a) in MODELS.items():
        segments, groups = build_support_classes(H)
        model_anchor_tests = 0
        model_shift_tests = 0
        for group_id, group in enumerate(groups):
            baseline_intervals = aligned_for_anchor(group, 0, 0)
            baseline_components, baseline_gaps = normalized_components(baseline_intervals)
            baseline_partition = overlap_partition(baseline_intervals)
            for anchor_index in range(len(group)):
                for k in (-2, -1, 0, 1, 2):
                    candidate = aligned_for_anchor(group, anchor_index, k)
                    components, gaps = normalized_components(candidate)
                    partition = overlap_partition(candidate)
                    assert components == baseline_components, (
                        name, group_id, anchor_index, k,
                        "normalized maximal components depend on representative",
                        baseline_components, components
                    )
                    assert gaps == baseline_gaps, (
                        name, group_id, anchor_index, k,
                        "normalized strict gaps depend on representative",
                        baseline_gaps, gaps
                    )
                    assert partition == baseline_partition, (
                        name, group_id, anchor_index, k,
                        "segment connectivity partition depends on representative",
                        baseline_partition, partition
                    )
                    model_anchor_tests += 1
                    if k:
                        model_shift_tests += 1
        total_classes += len(groups)
        total_anchor_tests += model_anchor_tests
        total_shift_tests += model_shift_tests
        print(
            f"{name}: {len(segments)} segments; {len(groups)} support classes; "
            f"{model_anchor_tests} alternate-anchor/translation tests; "
            f"{model_shift_tests} nonzero representative shifts."
        )
    print(
        f"PASS: {total_classes} support classes; {total_anchor_tests} exact representative tests; "
        f"{total_shift_tests} nonzero integer-direction shifts."
    )
    print("PASS: normalized interval components, strict gaps, and segment connectivity partitions are invariant.")
    print("Scope: finite translated-support families; no global torus-edge or CW-completeness claim.")


if __name__ == "__main__":
    main()
