#!/usr/bin/env python3
"""Stage 583-CB: deterministic shared gauge-column catalogue over F5."""
from __future__ import annotations
import gzip, hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import borromean_stage583bk_f5_fox_module as bk
import borromean_stage583bn_sylow5_restriction as bn
import borromean_stage583bs_complement_lifting_f5 as bs
import borromean_stage583bt_block_action_f5 as bt

OUT = ROOT / "artifacts/borromean_stage583cb_gauge_columns_f5.jsonl.gz"
MANIFEST = ROOT / "artifacts/borromean_stage583cb_gauge_columns_f5.manifest.json"
CELLS = [(i, j) for i in range(5) for j in range(5)]

def ge(a, b):
    return a[0] >= b[0] and a[1] >= b[1]

def reconstruct_cell_dimensions():
    identity = (bk.IDENTITY, bk.IDENTITY)
    rels = []
    for word in bk.RELATORS:
        blocks, end = bk.fox_blocks(word)
        assert end == identity
        bk.check_fundamental_identity(word, blocks, end)
        rels.append(blocks)
    low, high, _ = bk.build_bases(rels, bn.adjacent_generators())
    assert len(low) == len(high) == 296
    pivots = sorted(low)
    free = [i for i in range(bk.D) if i not in set(pivots)]
    assert len(free) == 1579
    free_index = {ambient: i for i, ambient in enumerate(free)}
    cycle = (1, 2, 3, 4, 0)
    actions = [
        bn.quotient_action((cycle, bk.IDENTITY), free, free_index, low, pivots),
        bn.quotient_action((bk.IDENTITY, cycle), free, free_index, low, pivots),
    ]
    xcols, ycols = (bn.difference_columns(a) for a in actions)
    F = {(i, j): [
        bs.apply_power(ycols, bs.apply_power(xcols, {q: 1}, i), j)
        for q in range(len(free))
    ] for i in range(6) for j in range(6)}
    vectors, bycell = [], {c: [] for c in CELLS}
    for i, j in CELLS:
        denominator = {}
        for col in F[i + 1, j] + F[i, j + 1]:
            bt.insert_basis(denominator, col)
        for vector in F[i, j]:
            if bt.insert_basis(denominator, vector):
                bycell[i, j].append(len(vectors))
                vectors.append(vector)
    assert len(vectors) == 1579
    return {cell: len(indices) for cell, indices in bycell.items()}, hashlib.sha256(bk.INPUT.read_bytes()).hexdigest()

def main():
    dims, input_sha = reconstruct_cell_dimensions()
    assert sum(dims.values()) == 1579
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
                by_displacement[key] = by_displacement.get(key, 0) + dims[target] * dims[source]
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
    assert count == 791676
    assert sum(by_displacement.values()) == count

    # Independently parse the gzip stream to certify genuine JSONL framing.
    audit_count = 0
    audit_hash = hashlib.sha256()
    with gzip.open(OUT, "rt", encoding="utf-8", newline="") as check:
        for expected_id, raw in enumerate(check):
            record = json.loads(raw)
            assert record["column_id"] == expected_id
            assert record["field"] == "F5"
            assert record["shared_by"] == ["X", "Y"]
            assert len(record["gauge_block_target"]) == 2
            assert len(record["gauge_block_source"]) == 2
            audit_count += 1
            audit_hash.update(raw.encode("utf-8"))
    assert audit_count == count
    assert audit_hash.hexdigest() == digest.hexdigest()
    manifest = {
        "stage": "583-CB", "field": "F5",
        "source_stage": "583-BZ",
        "source_input_sha256": input_sha,
        "column_count": count,
        "column_identity": "One deterministic column per scalar entry of each strictly filtration-raising block N[target,source]; identical IDs are shared by X and Y.",
        "ordering": "lexicographic target cell, lexicographic source cell, target coordinate, source coordinate",
        "variables_by_displacement": dict(sorted(by_displacement.items())),
        "uncompressed_jsonl_sha256": digest.hexdigest(),
        "compressed_jsonl_sha256": hashlib.sha256(OUT.read_bytes()).hexdigest(),
        "artifact": OUT.name,
        "scope_limit": "This catalogue defines the common unknown-column universe only. It does not contain equation rows or coefficients and makes no rank, consistency, or solution-space claim."
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(json.dumps(manifest, sort_keys=True))

if __name__ == "__main__":
    main()
