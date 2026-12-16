#!/usr/bin/env python3
"""Stage 583-CB: deterministic shared gauge-column catalogue over F5."""
from __future__ import annotations
import gzip, hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "certificados/borromean_stage583bz_triangular_gauge_f5.json"
OUT = ROOT / "artifacts/borromean_stage583cb_gauge_columns_f5.jsonl.gz"
MANIFEST = ROOT / "artifacts/borromean_stage583cb_gauge_columns_f5.manifest.json"
CELLS = [(i, j) for i in range(5) for j in range(5)]

def ge(a, b):
    return a[0] >= b[0] and a[1] >= b[1]

def main():
    raw = SOURCE.read_bytes()
    src = json.loads(raw)
    assert src["stage"] == "583-BZ" and src["field"] == "F5"
    dims = {tuple(map(int, k.split(","))): v
            for k, v in src["cell_dimensions"].items()}
    assert set(dims) == set(CELLS)
    assert sum(dims.values()) == src["basis_dimension"] == 1579

    OUT.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    by_displacement = {}
    digest = hashlib.sha256()
    with gzip.open(OUT, "wt", encoding="utf-8", newline="\n") as stream:
        for target in CELLS:
            for source in CELLS:
                if target == source or not ge(target, source):
                    continue
                dx, dy = target[0] - source[0], target[1] - source[1]
                key = f"{dx},{dy}"
                block_count = dims[target] * dims[source]
                by_displacement[key] = by_displacement.get(key, 0) + block_count
                for row in range(dims[target]):
                    for col in range(dims[source]):
                        record = {
                            "column_id": count,
                            "gauge_block_target": list(target),
                            "gauge_block_source": list(source),
                            "target_coordinate": row,
                            "source_coordinate": col,
                            "displacement": [dx, dy],
                            "total_degree": dx + dy,
                            "field": "F5",
                            "shared_by": ["X", "Y"],
                        }
                        line = json.dumps(record, sort_keys=True, separators=(",", ":"))
                        stream.write(line + "\n")
                        digest.update((line + "\n").encode())
                        count += 1

    assert count == src["global_gauge_unknowns"] == 791676
    assert sum(by_displacement.values()) == count
    compressed_sha = hashlib.sha256(OUT.read_bytes()).hexdigest()
    manifest = {
        "stage": "583-CB",
        "field": "F5",
        "source_stage": "583-BZ",
        "source_certificate_sha256": hashlib.sha256(raw).hexdigest(),
        "column_count": count,
        "column_identity": "One deterministic column per scalar entry of each strictly filtration-raising block N[target,source]; the same column IDs are used in both X and Y equations.",
        "ordering": "lexicographic target cell, lexicographic source cell, target coordinate, source coordinate",
        "variables_by_displacement": dict(sorted(by_displacement.items())),
        "uncompressed_jsonl_sha256": digest.hexdigest(),
        "compressed_jsonl_sha256": compressed_sha,
        "artifact": OUT.name,
        "scope_limit": "This catalogue defines the common unknown-column universe only. It does not contain equation rows or coefficients and makes no rank, consistency, or solution-space claim."
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(json.dumps(manifest, sort_keys=True))

if __name__ == "__main__":
    main()
