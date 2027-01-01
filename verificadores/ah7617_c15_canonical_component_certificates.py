#!/usr/bin/env python3
"""AH.7.617-C15: canonical finite certificates for support components."""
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


def certificate(values):
    intervals = [(lo, hi) for _, lo, hi in values]
    components, gaps = merge_intervals(intervals)
    origin = components[0][0]
    normalized_segments = tuple(sorted(
        (edge_id, lo - origin, hi - origin)
        for edge_id, lo, hi in values
    ))
    blocks = []
    for clo, chi in components:
        members = tuple(sorted(
            edge_id for edge_id, lo, hi in values
            if clo <= lo and hi <= chi
        ))
        left = tuple(sorted(edge_id for edge_id, lo, hi in values if lo == clo))
        right = tuple(sorted(edge_id for edge_id, lo, hi in values if hi == chi))
        assert members and left and right
        blocks.append((members, clo - origin, chi - origin, left, right))
    normalized_gaps = tuple((lo - origin, hi - origin) for lo, hi in gaps)
    return normalized_segments, tuple(blocks), normalized_gaps


def main():
    classes = 0
    certificates = 0
    for name, (H, a) in MODELS.items():
        segments, groups = build_support_classes(H)
        model_certificates = 0
        for group_id, group in enumerate(groups):
            baseline = certificate(aligned(group, 0))
            for anchor_index in range(len(group)):
                candidate = certificate(aligned(group, anchor_index))
                assert candidate == baseline, (
                    name, group_id, anchor_index,
                    "canonical component certificate depends on anchor",
                    baseline, candidate
                )
                model_certificates += 1
        classes += len(groups)
        certificates += model_certificates
        print(f"{name}: {len(segments)} segments; {len(groups)} support classes; {model_certificates} canonical certificates checked.")
    print(f"PASS: {classes} support classes; {certificates} anchor-independent certificates.")
    print("PASS: each component records segment membership, normalized rational endpoints, and endpoint witnesses.")
    print("Scope: certificates are canonical only within the enumerated finite support families; no global torus/CW completeness claim.")


if __name__ == "__main__":
    main()
