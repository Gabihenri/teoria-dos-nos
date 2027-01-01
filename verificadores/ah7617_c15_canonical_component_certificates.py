#!/usr/bin/env python3
"""AH.7.617-C15: anchor-independent finite component signatures."""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
mod = runpy.run_path(str(ROOT / "verificadores/ah7610_c15_maximal_interval_components.py"))
MODELS = mod["MODELS"]
build_support_classes = mod["build_support_classes"]
align = mod["align"]
dot = mod["dot"]
merge_intervals = mod["merge_intervals"]


def aligned(group, anchor_index):
    anchor = group[anchor_index][0]
    d = group[anchor_index][2]
    values = []
    for edge_id, (p, q, direction, I) in enumerate(group):
        assert direction == d
        found = align(anchor, p, d)
        assert found is not None
        z, _ = found
        shift = dot(z, d) / dot(d, d)
        values.append((edge_id, I[0] + shift, I[1] + shift))
    return values


def signature(values):
    intervals = [(lo, hi) for _, lo, hi in values]
    components, gaps = merge_intervals(intervals)
    # Absolute positions and endpoint witness labels depend on the chosen cut/anchor.
    # The invariant signature retains the segment partition and metric data.
    blocks = []
    for clo, chi in components:
        members = tuple(sorted(
            edge_id for edge_id, lo, hi in values
            if clo <= lo and hi <= chi
        ))
        blocks.append((members, chi - clo))
    gap_lengths = tuple(sorted(hi - lo for lo, hi in gaps))
    segment_lengths = tuple(sorted(hi - lo for _, lo, hi in values))
    return tuple(sorted(blocks)), tuple(sorted(gap_lengths)), segment_lengths


def main():
    classes = 0
    checks = 0
    for name, (H, a) in MODELS.items():
        segments, groups = build_support_classes(H)
        model_checks = 0
        for group_id, group in enumerate(groups):
            baseline = signature(aligned(group, 0))
            for anchor_index in range(len(group)):
                candidate = signature(aligned(group, anchor_index))
                assert candidate == baseline, (
                    name, group_id, anchor_index,
                    "anchor-independent component signature mismatch",
                    baseline, candidate
                )
                model_checks += 1
        classes += len(groups)
        checks += model_checks
        print(f"{name}: {len(segments)} segments; {len(groups)} support classes; {model_checks} invariant signatures checked.")
    print(f"PASS: {classes} support classes; {checks} anchor-independent signature comparisons.")
    print("PASS: component membership, component lengths, gap lengths, and segment lengths are invariant.")
    print("Convention: absolute endpoint coordinates and endpoint witness labels are not canonical without a chosen cut.")
    print("Scope: finite translated-support families only; no global torus/CW completeness claim.")


if __name__ == "__main__":
    main()
