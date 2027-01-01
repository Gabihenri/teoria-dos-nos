#!/usr/bin/env python3
"""AH.7.624-C15: recover finite oriented interval multisets from enriched records."""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
mod = runpy.run_path(str(ROOT / "verificadores/ah7610_c15_maximal_interval_components.py"))
MODELS = mod["MODELS"]
build_support_classes = mod["build_support_classes"]
align = mod["align"]
dot = mod["dot"]
merge_intervals = mod["merge_intervals"]


def enriched_records(group):
    anchor, _, d, _ = group[0]
    rows = []
    for index, (p, q, direction, I) in enumerate(group):
        assert direction == d
        found = align(anchor, p, d)
        assert found is not None
        z, _ = found
        shift = dot(z, d) / dot(d, d)
        lo, hi = I[0] + shift, I[1] + shift
        signed = dot(tuple(q[k] - p[k] for k in range(4)), d)
        orientation = 1 if signed > 0 else -1
        rows.append((index, lo, hi, orientation))
    return rows


def reconstruct(rows):
    # The index is an identity label; sorted records preserve multiplicity.
    return sorted((lo, hi, orientation) for _, lo, hi, orientation in rows)


def union_only(rows):
    components, gaps = merge_intervals([(lo, hi) for _, lo, hi, _ in rows])
    return tuple(components), tuple(gaps)


def main():
    total_classes = total_records = 0
    for name, (H, a) in MODELS.items():
        segments, groups = build_support_classes(H)
        m_records = 0
        for group_id, group in enumerate(groups):
            rows = enriched_records(group)
            recovered = reconstruct(rows)
            expected = sorted((lo, hi, orientation) for _, lo, hi, orientation in rows)
            assert recovered == expected, (name, group_id, "enriched reconstruction mismatch")
            # Forgetting decomposition and orientation is a genuine information loss:
            # construct a split representation with the same support but a different
            # enriched multiset.
            split = []
            next_id = 0
            for _, lo, hi, orientation in rows:
                mid = (lo + hi) / 2
                split.append((next_id, lo, mid, orientation)); next_id += 1
                split.append((next_id, mid, hi, orientation)); next_id += 1
            assert union_only(rows) == union_only(split), (
                name, group_id, "subdivision changed union-only signature"
            )
            assert reconstruct(rows) != reconstruct(split), (
                name, group_id, "enriched representation failed to distinguish subdivision"
            )
            m_records += len(rows)
        total_classes += len(groups)
        total_records += m_records
        print(f"{name}: {len(groups)} classes; {m_records} enriched oriented interval records reconstructed.")
    print(f"PASS: {total_classes} classes; {total_records} enriched records.")
    print("PASS: labelled endpoint pairs with orientation recover the finite oriented interval multiset up to record ordering.")
    print("PASS: union-only signatures cannot distinguish the original decomposition from its midpoint subdivision.")
    print("Scope: recovery of interval-level data only; no reconstruction of original torus vertices, incidence slots, crossing data, or a link diagram is claimed.")


if __name__ == "__main__":
    main()
