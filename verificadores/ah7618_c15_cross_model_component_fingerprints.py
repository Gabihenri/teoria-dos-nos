#!/usr/bin/env python3
"""AH.7.618-C15: compare finite support-component fingerprints across models."""
from pathlib import Path
from itertools import combinations
import runpy

ROOT = Path(__file__).resolve().parents[1]
mod = runpy.run_path(str(ROOT / "verificadores/ah7610_c15_maximal_interval_components.py"))
MODELS = mod["MODELS"]
build_support_classes = mod["build_support_classes"]
align = mod["align"]
dot = mod["dot"]
merge_intervals = mod["merge_intervals"]


def class_fingerprint(group):
    anchor = group[0][0]
    d = group[0][2]
    intervals = []
    for p, q, direction, I in group:
        assert direction == d
        found = align(anchor, p, d)
        assert found is not None
        z, _ = found
        shift = dot(z, d) / dot(d, d)
        intervals.append((I[0] + shift, I[1] + shift))
    components, gaps = merge_intervals(intervals)
    component_lengths = tuple(sorted(hi - lo for lo, hi in components))
    gap_lengths = tuple(sorted(hi - lo for lo, hi in gaps))
    segment_lengths = tuple(sorted(hi - lo for lo, hi in intervals))
    return (len(group), len(components), component_lengths, gap_lengths, segment_lengths)


def model_fingerprint(H):
    segments, groups = build_support_classes(H)
    classes = tuple(sorted(class_fingerprint(group) for group in groups))
    return len(segments), len(groups), classes


def main():
    fingerprints = {}
    for name, (H, a) in MODELS.items():
        fp = model_fingerprint(H)
        fingerprints[name] = fp
        segment_count, class_count, classes = fp
        profile_counts = {}
        for item in classes:
            profile_counts[item] = profile_counts.get(item, 0) + 1
        print(f"{name}: {segment_count} segments; {class_count} support classes; {len(profile_counts)} distinct class profiles.")
        for profile, multiplicity in sorted(profile_counts.items(), key=lambda item: repr(item[0])):
            print(f"  multiplicity={multiplicity}; profile={profile}")

    for left, right in combinations(sorted(fingerprints), 2):
        a, b = fingerprints[left], fingerprints[right]
        equal = a == b
        print(f"COMPARE {left}/{right}: {'equal finite fingerprints' if equal else 'different finite fingerprints'}")
        if not equal:
            ca, cb = a[2], b[2]
            only_a = tuple(sorted(set(ca) - set(cb)))
            only_b = tuple(sorted(set(cb) - set(ca)))
            print(f"  profiles only in {left}: {only_a}")
            print(f"  profiles only in {right}: {only_b}")

    print("PASS: exact rational finite fingerprints computed and pairwise compared.")
    print("Scope: differences/equalities concern only the enumerated support classes and chosen finite edge family; they are not by themselves topological non-isomorphism/isomorphism certificates.")


if __name__ == "__main__":
    main()
