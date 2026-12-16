#!/usr/bin/env python3
"""Stage 583-CC: export exact sparse coupled gauge equations over F5."""
# Source input is restored and hash-checked by verify-stage583cc.yml.
# Deterministic export; no rank or consistency claims are made here.
from __future__ import annotations
import gzip, hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import borromean_stage583bk_f5_fox_module as bk
import borromean_stage583bn_sylow5_restriction as bn
import borromean_stage583bs_complement_lifting_f5 as bs
import borromean_stage583bt_block_action_f5 as bt

P = 5
CELLS = [(i, j) for i in range(5) for j in range(5)]
OUT = ROOT / "artifacts/borromean_stage583cc_sparse_equations_f5.jsonl.gz"
MANIFEST = ROOT / "artifacts/borromean_stage583cc_sparse_equations_f5.manifest.json"

def ge(a, b):
    return a[0] >= b[0] and a[1] >= b[1]

def allowed(name, T, S):
    return T == (S[0] + 1, S[1]) if name == "x" else T == (S[0], S[1] + 1)

def reconstruct():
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
    fi = {a: i for i, a in enumerate(free)}
    cyc = (1, 2, 3, 4, 0)
    acts = [
        bn.quotient_action((cyc, bk.IDENTITY), free, fi, low, pivots),
        bn.quotient_action((bk.IDENTITY, cyc), free, fi, low, pivots),
    ]
    xcols, ycols = (bn.difference_columns(a) for a in acts)
    F = {(i, j): [
        bs.apply_power(ycols, bs.apply_power(xcols, {q: 1}, i), j)
        for q in range(len(free))
    ] for i in range(6) for j in range(6)}
    vectors, bycell = [], {c: [] for c in CELLS}
    for i, j in CELLS:
        den = {}
        for col in F[i + 1, j] + F[i, j + 1]:
            bt.insert_basis(den, col)
        for v in F[i, j]:
            if bt.insert_basis(den, v):
                bycell[i, j].append(len(vectors))
                vectors.append(v)
    assert len(vectors) == 1579
    echelon = {}
    for k, v in enumerate(vectors):
        assert bt.insert_with_coordinates(echelon, v, k)
    assert len(echelon) == 1579
    dims = {c: len(bycell[c]) for c in CELLS}
    mats = {}
    for name, cols in (("x", xcols), ("y", ycols)):
        coord_cols = [
            bt.coordinates(echelon, bs.apply_power(cols, v, 1))
            for v in vectors
        ]
        blocks = {}
        for S in CELLS:
            for T in CELLS:
                if not ge(T, S) or not dims[T] or not dims[S]:
                    continue
                entries = []
                for colidx in bycell[S]:
                    entries.append({
                        r: coord_cols[colidx][r] % P
                        for r in bycell[T]
                        if coord_cols[colidx].get(r, 0) % P
                    })
                if any(entries):
                    blocks[T, S] = entries
        mats[name] = blocks
    return dims, bycell, mats, hashlib.sha256(bk.INPUT.read_bytes()).hexdigest()

def main():
    dims, bycell, mats, input_sha = reconstruct()
    assert sum(dims.values()) == 1579

    # Column IDs exactly match the Stage 583-CB lexicographic catalogue.
    col_offsets, ncols = {}, 0
    for T in CELLS:
        for S in CELLS:
            if T != S and ge(T, S):
                col_offsets[T, S] = ncols
                ncols += dims[T] * dims[S]
    assert ncols == 791676

    OUT.parent.mkdir(parents=True, exist_ok=True)
    row_hash = hashlib.sha256()
    row_count = nnz = rhs_nnz = 0
    per_operator = {}
    with gzip.open(OUT, "wt", encoding="utf-8", newline="\n") as stream:
        for name in ("x", "y"):
            op_rows = op_nnz = op_rhs = 0
            for T in CELLS:
                for S in CELLS:
                    if not ge(T, S) or allowed(name, T, S):
                        continue
                    dt, ds = dims[T], dims[S]
                    current = mats[name].get((T, S), [])
                    for ti, t_global in enumerate(bycell[T]):
                        for sj, s_global in enumerate(bycell[S]):
                            coeff = {}
                            # G[T,U] N[U,S]
                            for U in CELLS:
                                if U == S or not ge(U, S) or not ge(T, U):
                                    continue
                                block = mats[name].get((T, U))
                                if not block:
                                    continue
                                base = col_offsets[U, S]
                                for ui, u_global in enumerate(bycell[U]):
                                    value = block[ui].get(t_global, 0) % P
                                    if value:
                                        cid = base + ui * ds + sj
                                        coeff[cid] = (coeff.get(cid, 0) + value) % P
                            # -N[T,U] G[U,S]
                            for U in CELLS:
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
                                        coeff[cid] = (coeff.get(cid, 0) - value) % P
                            coeff = {k: v for k, v in sorted(coeff.items()) if v % P}
                            rhs = (-(current[sj].get(t_global, 0) if current else 0)) % P
                            record = {
                                "row_id": row_count,
                                "operator": name,
                                "target_cell": list(T),
                                "source_cell": list(S),
                                "target_coordinate": ti,
                                "source_coordinate": sj,
                                "coefficients": [[k, v] for k, v in coeff.items()],
                                "rhs": rhs,
                                "field": "F5",
                            }
                            line = json.dumps(record, sort_keys=True, separators=(",", ":"))
                            stream.write(line + "\n")
                            row_hash.update((line + "\n").encode())
                            row_count += 1
                            op_rows += 1
                            nnz += len(coeff)
                            op_nnz += len(coeff)
                            if rhs:
                                rhs_nnz += 1
                                op_rhs += 1
            per_operator[name] = {
                "scalar_rows": op_rows,
                "coefficient_nonzeros": op_nnz,
                "nonzero_rhs_rows": op_rhs,
            }

    assert per_operator["x"]["scalar_rows"] == 814303
    assert per_operator["y"]["scalar_rows"] == 814853
    assert row_count == 1629156

    # Re-open the compressed stream and independently validate JSONL framing,
    # row IDs, field values, sorted unique columns, and aggregate counters.
    audit_hash = hashlib.sha256()
    audit_rows = audit_nnz = audit_rhs = 0
    audit_by_operator = {"x": 0, "y": 0}
    with gzip.open(OUT, "rt", encoding="utf-8", newline="") as check:
        for expected_id, raw in enumerate(check):
            record = json.loads(raw)
            assert record["row_id"] == expected_id
            assert record["operator"] in ("x", "y")
            assert record["field"] == "F5"
            assert 0 <= record["rhs"] < P
            pairs = record["coefficients"]
            ids = [pair[0] for pair in pairs]
            assert ids == sorted(set(ids))
            assert all(0 <= cid < ncols and 1 <= value < P for cid, value in pairs)
            audit_nnz += len(pairs)
            audit_rhs += bool(record["rhs"])
            audit_by_operator[record["operator"]] += 1
            audit_rows += 1
            audit_hash.update(raw.encode("utf-8"))
    assert audit_rows == row_count
    assert audit_nnz == nnz
    assert audit_rhs == rhs_nnz
    assert audit_by_operator == {k: v["scalar_rows"] for k, v in per_operator.items()}
    assert audit_hash.hexdigest() == row_hash.hexdigest()

    manifest = {
        "stage": "583-CC", "field": "F5", "source_stage": "583-BY",
        "source_input_sha256": input_sha,
        "column_catalogue": "Stage 583-CB; IDs follow its lexicographic block/coordinate ordering",
        "global_shared_columns": ncols,
        "scalar_rows": row_count,
        "coefficient_nonzeros": nnz,
        "nonzero_rhs_rows": rhs_nnz,
        "per_operator": per_operator,
        "equation": "G[T,S] + sum_U G[T,U]N[U,S] - sum_U N[T,U]G[U,S] = 0 over F5",
        "row_order": "operator x then y; lexicographic target cell, source cell, target coordinate, source coordinate",
        "uncompressed_jsonl_sha256": row_hash.hexdigest(),
        "compressed_jsonl_sha256": hashlib.sha256(OUT.read_bytes()).hexdigest(),
        "artifact": OUT.name,
        "scope_limit": "Exact sparse equation export only. No row reduction, rank, consistency, nullity, or solution-space conclusion is asserted."
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(json.dumps(manifest, sort_keys=True))

if __name__ == "__main__":
    main()
