#!/usr/bin/env python3
"""AH.7.622-C15: invariance of finite interval unions under redundant additions."""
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
    result = []
    for i, (p, q, direction, I) in enumerate(group):
        assert direction == d
        found = align(anchor, p, d)
        assert found is not None
        z, _ = found
        shift = dot(z, d) / dot(d, d)
        result.append((i, I[0] + shift, I[1] + shift))
    return result


def signature(records):
    return merge_intervals([(lo, hi) for _, lo, hi in records])


def redundant_intervals(records):
    additions = []
    next_id = len(records)
    for i, lo, hi in records:
        width = hi - lo
        # Strictly interior subintervals; each is contained in its source interval.
        additions.append((next_id, lo + width / 4, hi - width / 4))
        next_id += 1
        # Exact duplicate interval is also redundant and tests multiplicity handling.
        additions.append((next_id, lo, hi))
        next_id += 1
    return additions


def main():
    total_classes = total_original = total_added = 0
    for name, (H, a) in MODELS.items():
        segments, groups = build_support_classes(H)
        m_original = m_added = 0
        for group_id, group in enumerate(groups):
            records = lift(group)
            before = signature(records)
            extra = redundant_intervals(records)
            after = signature(records + extra)
            assert before == after, (
                name, group_id, "redundant additions changed union components or gaps",
                before, after
            )
            # Each added interval must be contained in exactly one original component.
            comps, gaps = before
            for item_id, lo, hi in extra:
                owners = [j for j, (a0, b0) in enumerate(comps)
                          if a0 <= lo and hi <= b0]
                assert len(owners) == 1, (
                    name, group_id, item_id, "redundant interval has non-unique owner", owners
                )
            m_original += len(records)
            m_added += len(extra)
        total_classes += len(groups)
        total_original += m_original
        total_added += m_added
        print(f"{name}: {len(groups)} support classes; {m_original} original intervals; {m_added} redundant additions; union signature unchanged.")
    print(f"PASS: {total_classes} support classes; {total_original} original intervals; {total_added} redundant additions.")
    print("PASS: adding contained subintervals and exact duplicates preserves all finite union components and strict gaps.")
    print("Scope: set-theoretic union invariance for generated redundant intervals in the enumerated finite families; combinatorial segment multiplicities and global geometric completeness remain separate.")


if __name__ == "__main__":
    main()
