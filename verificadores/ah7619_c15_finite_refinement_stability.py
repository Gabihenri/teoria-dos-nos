#!/usr/bin/env python3
"""AH.7.619-C15: monotonic stability under nested finite segment refinements."""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
mod = runpy.run_path(str(ROOT / "verificadores/ah7610_c15_maximal_interval_components.py"))
MODELS = mod["MODELS"]
build_support_classes = mod["build_support_classes"]
align = mod["align"]
dot = mod["dot"]
merge_intervals = mod["merge_intervals"]


def aligned_prefix(group, count):
    anchor = group[0][0]
    d = group[0][2]
    intervals = []
    for p, q, direction, I in group[:count]:
        assert direction == d
        found = align(anchor, p, d)
        assert found is not None
        z, _ = found
        shift = dot(z, d) / dot(d, d)
        intervals.append((I[0] + shift, I[1] + shift))
    return intervals


def components(intervals):
    return merge_intervals(intervals)[0]


def verify_nested(old, new):
    # Every old component must be contained in one new component.
    for lo, hi in old:
        owners = [(a, b) for a, b in new if a <= lo and hi <= b]
        assert len(owners) == 1, ("old component split or lost under refinement", (lo, hi), owners)


def main():
    total_classes = 0
    total_refinements = 0
    total_merges_or_stable = 0
    total_component_drops = 0
    for name, (H, a) in MODELS.items():
        segments, groups = build_support_classes(H)
        model_refinements = 0
        model_drops = 0
        for group_id, group in enumerate(groups):
            n = len(group)
            if n < 2:
                continue
            # Nested checkpoints include first, midpoint, three-quarter and full class.
            checkpoints = sorted(set((1, max(1, n // 4), max(1, n // 2),
                                      max(1, (3 * n) // 4), n)))
            previous = None
            for count in checkpoints:
                current = components(aligned_prefix(group, count))
                if previous is not None:
                    verify_nested(previous, current)
                    model_refinements += 1
                    model_drops += len(previous) - len(current)
                previous = current
        total_classes += len(groups)
        total_refinements += model_refinements
        total_component_drops += model_drops
        print(f"{name}: {len(segments)} segments; {len(groups)} support classes; {model_refinements} nested refinement comparisons; {model_drops} component mergers.")
    print(f"PASS: {total_classes} support classes; {total_refinements} nested comparisons; {total_component_drops} component-count drops.")
    print("PASS: under nested addition of intervals, each pre-existing component remains contained in exactly one later component; new disjoint components may appear and existing components may merge.")
    print("Scope: this certifies non-splitting of pre-existing components for prefixes of the enumerated finite families; it does not assert non-increase of component count or global stabilization.")


if __name__ == "__main__":
    main()
