#!/usr/bin/env python3
"""Stage 583-CZ.3-AF: retain the two pre-summation CC coefficient contributions."""
from __future__ import annotations
import collections, gzip, hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import borromean_stage583cc_exportar_equacoes_esparsas_f5 as cc

P = 5
OUT = ROOT / "artifacts/borromean_stage583cz3af_edge_provenance_f5.jsonl.gz"
MANIFEST = ROOT / "artifacts/borromean_stage583cz3af_edge_provenance_f5.manifest.json"

def ge(a, b):
    return a[0] >= b[0] and a[1] >= b[1]

def allowed(name, T, S):
    return T == (S[0] + 1, S[1]) if name == "x" else T == (S[0], S[1] + 1)

def main():
    dims, bycell, mats, input_sha = cc.reconstruct()
    cells = cc.CELLS
    col_offsets, ncols = {}, 0
    for T in cells:
        for S in cells:
            if T != S and ge(T, S):
                col_offsets[T, S] = ncols
                ncols += dims[T] * dims[S]
    assert ncols == 791676

    totals = collections.Counter()
    by_operator = {k: collections.Counter() for k in ("x", "y")}
    by_class = collections.Counter()
    row_count = edge_count = 0
    digest = hashlib.sha256()
    OUT.parent.mkdir(parents=True, exist_ok=True)

    with gzip.open(OUT, "wt", encoding="utf-8", newline="\n") as stream:
        for name in ("x", "y"):
            for T in cells:
                for S in cells:
                    if not ge(T, S) or allowed(name, T, S):
                        continue
                    current = mats[name].get((T, S), [])
                    for ti, t_global in enumerate(bycell[T]):
                        for sj, s_global in enumerate(bycell[S]):
                            left, right = {}, {}

                            # Positive contribution: G[T,U] N[U,S].
                            for U in cells:
                                if U == S or not ge(U, S) or not ge(T, U):
                                    continue
                                block = mats[name].get((T, U))
                                if not block:
                                    continue
                                base = col_offsets[U, S]
                                for ui, u_global in enumerate(bycell[U]):
                                    value = block[ui].get(t_global, 0) % P
                                    if value:
                                        cid = base + ui * dims[S] + sj
                                        left[cid] = (left.get(cid, 0) + value) % P

                            # Negative contribution: -N[T,U] G[U,S].
                            for U in cells:
                                if U == T or not ge(T, U) or not ge(U, S):
                                    continue
                                block = mats[name].get((U, S))
                                if not block:
                                    continue
                                base = col_offsets[T, U]
                                for ui, u_global in enumerate(bycell[U]):
                                    value = block[sj].get(u_global, 0) % P
                                    if value:
                                        cid = base + ti * dims[U] + ui
                                        right[cid] = (right.get(cid, 0) - value) % P

                            for cid in sorted(set(left) | set(right)):
                                lv, rv = left.get(cid, 0), right.get(cid, 0)
                                final = (lv + rv) % P
                                if lv and rv:
                                    kind = "both_cancel" if final == 0 else "both_sum"
                                elif lv:
                                    kind = "left_only"
                                elif rv:
                                    kind = "right_only"
                                else:
                                    raise AssertionError("empty contribution emitted")
                                totals[kind] += 1
                                by_operator[name][kind] += 1
                                if final:
                                    edge_count += 1
                                    by_class[kind] += 1
                                    record = [row_count, cid, lv, rv, final]
                                    line = json.dumps(record, separators=(",", ":"))
                                    stream.write(line + "\n")
                                    digest.update((line + "\n").encode())
                                else:
                                    totals["cancelled_columns"] += 1
                                    by_operator[name]["cancelled_columns"] += 1
                            row_count += 1

    assert row_count == 1629156
    assert edge_count == 2984225
    assert sum(by_class.values()) == edge_count
    manifest = {
        "stage": "583-CZ.3-AF-pre-summation-edge-provenance",
        "status": "passed",
        "field": "F5",
        "source_input_sha256": input_sha,
        "rows": row_count,
        "columns": ncols,
        "final_nonzero_edges": edge_count,
        "final_edge_class_counts": dict(sorted(by_class.items())),
        "pre_summation_nonzero_column_contributions": {
            "left_positive": sum(v for k,v in totals.items() if k in ("left_only","both_sum","both_cancel")),
            "right_negative": sum(v for k,v in totals.items() if k in ("right_only","both_sum","both_cancel"))
        },
        "column_contribution_partition": dict(sorted(totals.items())),
        "by_operator": {k:dict(sorted(v.items())) for k,v in by_operator.items()},
        "edge_file_sha256_uncompressed": digest.hexdigest(),
        "edge_file": OUT.name,
        "record_format": "[row_id, column_id, left_contribution, right_contribution, final_coefficient]",
        "scope_limit": "Exact provenance of each nonzero exported edge. Does not yet classify C8 cycles by their eight-edge provenance patterns or prove a positivity theorem."
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(json.dumps(manifest, sort_keys=True))

if __name__ == "__main__":
    main()
