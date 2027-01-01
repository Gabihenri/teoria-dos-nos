#!/usr/bin/env python3
"""AH.7.621-C15: exact incidence certificates for finite interval components."""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
mod = runpy.run_path(str(ROOT / "verificadores/ah7610_c15_maximal_interval_components.py"))
MODELS = mod["MODELS"]
build_support_classes = mod["build_support_classes"]
align = mod["align"]
dot = mod["dot"]
merge_intervals = mod["merge_intervals"]


def lifted_records(group):
    anchor, _, d, _ = group[0]
    out = []
    for i, (p, q, direction, I) in enumerate(group):
        assert direction == d
        found = align(anchor, p, d)
        assert found is not None
        z, _ = found
        shift = dot(z, d) / dot(d, d)
        out.append((i, I[0] + shift, I[1] + shift))
    return out


def certify(records):
    intervals = [(lo, hi) for _, lo, hi in records]
    comps, gaps = merge_intervals(intervals)
    assignments = {}
    for i, lo, hi in records:
        owners = [j for j, (a, b) in enumerate(comps) if a <= lo and hi <= b]
        assert len(owners) == 1, ("interval must have exactly one component owner", i, owners)
        assignments[i] = owners[0]
    for j, (a, b) in enumerate(comps):
        members = sorted(i for i, owner in assignments.items() if owner == j)
        assert members, ("empty component block", j)
        left = [i for i, lo, hi in records if lo == a and assignments[i] == j]
        right = [i for i, lo, hi in records if hi == b and assignments[i] == j]
        assert left and right, ("missing extremal endpoint witnesses", j, left, right)
    for (a, b), (c, d) in zip(comps, comps[1:]):
        assert b < c, ("components are not separated by a strict gap", (a, b), (c, d))
    assert len(gaps) == max(0, len(comps) - 1)
    return comps, gaps, assignments


def main():
    total_classes = total_intervals = total_components = total_gap_witnesses = 0
    for name, (H, a) in MODELS.items():
        segments, groups = build_support_classes(H)
        mcomp = mint = mgap = 0
        for group in groups:
            records = lifted_records(group)
            comps, gaps, assignment = certify(records)
            mint += len(records)
            mcomp += len(comps)
            mgap += len(gaps)
        total_classes += len(groups)
        total_intervals += mint
        total_components += mcomp
        total_gap_witnesses += mgap
        print(f"{name}: {len(groups)} support classes; {mint} intervals; {mcomp} components; {mgap} strict separating gaps.")
    assert total_gap_witnesses == total_components - total_classes
    print(f"PASS: {total_classes} classes, {total_intervals} intervals, {total_components} components, {total_gap_witnesses} strict gaps.")
    print("PASS: each interval has exactly one component owner; each component has exact left/right endpoint witnesses; consecutive components are strictly separated.")
    print("Scope: exact certificate for the finite interval families already enumerated; no global completeness claim.")


if __name__ == "__main__":
    main()
