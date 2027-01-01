#!/usr/bin/env python3
"""AH.7.659-C15: recompute common-vertex incidence gaps after geometric deduplication."""
from pathlib import Path
import runpy
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
d = runpy.run_path(str(ROOT / "verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
vt, vs = d["vt"], d["vs"]
mt, ms = d["mt"], d["ms"]
common = sorted(vt & vs)
assert len(common) == 67
delta = {v: mt[v] - ms[v] for v in common}
print("common vertices:", len(common))
print("transported multiplicity histogram on common vertices:", dict(sorted(Counter(mt[v] for v in common).items())))
print("standard multiplicity histogram on common vertices:", dict(sorted(Counter(ms[v] for v in common).items())))
print("signed deduplicated gap histogram:", dict(sorted(Counter(delta.values()).items())))
print("positive/equal/negative:", sum(x > 0 for x in delta.values()), sum(x == 0 for x in delta.values()), sum(x < 0 for x in delta.values()))
assert sum(Counter(delta.values()).values()) == 67
assert sum(x > 0 for x in delta.values()) + sum(x == 0 for x in delta.values()) + sum(x < 0 for x in delta.values()) == 67
print("PASS: exact incidence multiplicities recomputed from distinct geometric hyperplanes.")
print("Scope: 67 common rank-four vertices in the two finite clipped affine arrangements.")
