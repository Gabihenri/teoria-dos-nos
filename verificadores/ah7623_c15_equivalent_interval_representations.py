#!/usr/bin/env python3
"""AH.7.623-C15: distinct finite interval representations of the same union."""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
mod = runpy.run_path(str(ROOT / "verificadores/ah7610_c15_maximal_interval_components.py"))
MODELS = mod["MODELS"]
build_support_classes = mod["build_support_classes"]
align = mod["align"]
dot = mod["dot"]
merge_intervals = mod["merge_intervals"]


def lift(group):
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


def union_signature(records):
    components, gaps = merge_intervals([(lo, hi) for _, lo, hi in records])
    return tuple(components), tuple(gaps)


def split_representation(records):
    refined = []
    next_id = 0
    for _, lo, hi in records:
        mid = (lo + hi) / 2
        refined.append((next_id, lo, mid))
        next_id += 1
        refined.append((next_id, mid, hi))
        next_id += 1
    return refined


def duplicated_representation(records):
    return [(i, lo, hi) for i, lo, hi in records] + [
        (len(records) + i, lo, hi) for i, lo, hi in records
    ]


def main():
    total_classes = total_pairs = total_original = total_alternatives = 0
    for name, (H, a) in MODELS.items():
        segments, groups = build_support_classes(H)
        m_pairs = m_original = m_alt = 0
        for group_id, group in enumerate(groups):
            base = lift(group)
            base_sig = union_signature(base)
            # Splitting every interval at its rational midpoint changes the
            # representation while preserving the exact covered set.
            split = split_representation(base)
            split_sig = union_signature(split)
            assert split_sig == base_sig, (name, group_id, "subdivision changed union")
            assert len(split) == 2 * len(base)
            # Duplicating each interval changes multiplicity but not the union.
            duplicated = duplicated_representation(base)
            dup_sig = union_signature(duplicated)
            assert dup_sig == base_sig, (name, group_id, "duplication changed union")
            assert len(duplicated) == 2 * len(base)
            assert len({(lo, hi) for _, lo, hi in duplicated}) < len(duplicated)
            m_pairs += 2
            m_original += len(base)
            m_alt += len(split) + len(duplicated)
        total_classes += len(groups)
        total_pairs += m_pairs
        total_original += m_original
        total_alternatives += m_alt
        print(f"{name}: {len(groups)} support classes; {m_pairs} alternative representations checked; {m_original} original intervals; {m_alt} alternative intervals.")
    print(f"PASS: {total_classes} classes; {total_pairs} representation comparisons; {total_original} original intervals; {total_alternatives} alternative intervals.")
    print("PASS: midpoint subdivision and exact duplication preserve the union signature while changing representation size and/or multiplicities.")
    print("Scope: constructive equivalence examples for the enumerated finite families; no classification of all representations and no global geometric completeness claim.")


if __name__ == "__main__":
    main()
