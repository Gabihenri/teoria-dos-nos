#!/usr/bin/env python3
"""Independent cross-artifact audit for Stage 583-CB/CC over F5."""
from __future__ import annotations
import argparse, gzip, hashlib, io, json, zipfile
from pathlib import Path

def load_member(zip_path: Path, suffix: str):
    with zipfile.ZipFile(zip_path) as zf:
        names = [n for n in zf.namelist() if n.endswith(suffix)]
        manifests = [n for n in zf.namelist() if n.endswith(".manifest.json")]
        assert len(names) == len(manifests) == 1
        return zf.read(names[0]), json.loads(zf.read(manifests[0]))

def iter_jsonl_gzip(payload: bytes):
    with gzip.GzipFile(fileobj=io.BytesIO(payload), mode="rb") as gz:
        for raw in gz:
            assert raw.endswith(b"\n"), "JSONL record lacks terminating newline"
            yield raw, json.loads(raw)

def audit(columns_zip: Path, equations_zip: Path, output: Path):
    cb_payload, cbm = load_member(columns_zip, ".jsonl.gz")
    cc_payload, ccm = load_member(equations_zip, ".jsonl.gz")
    cb_zip_sha = hashlib.sha256(columns_zip.read_bytes()).hexdigest()
    cc_zip_sha = hashlib.sha256(equations_zip.read_bytes()).hexdigest()
    assert cbm["stage"] == "583-CB" and ccm["stage"] == "583-CC"
    assert cbm["field"] == ccm["field"] == "F5"
    assert cbm["source_input_sha256"] == ccm["source_input_sha256"]
    assert hashlib.sha256(cb_payload).hexdigest() == cbm["compressed_jsonl_sha256"]
    assert hashlib.sha256(cc_payload).hexdigest() == ccm["compressed_jsonl_sha256"]
    assert cbm["column_count"] == ccm["global_shared_columns"] == 791676

    cb_hash, columns = hashlib.sha256(), 0
    for raw, rec in iter_jsonl_gzip(cb_payload):
        assert rec["column_id"] == columns
        assert rec["field"] == "F5" and rec["shared_by"] == ["X", "Y"]
        T, S = rec["gauge_block_target"], rec["gauge_block_source"]
        assert len(T) == len(S) == 2 and T != S and T[0] >= S[0] and T[1] >= S[1]
        assert rec["displacement"] == [T[0]-S[0], T[1]-S[1]]
        assert rec["total_degree"] == sum(rec["displacement"])
        assert rec["target_coordinate"] >= 0 and rec["source_coordinate"] >= 0
        cb_hash.update(raw)
        columns += 1
    assert columns == cbm["column_count"]
    assert cb_hash.hexdigest() == cbm["uncompressed_jsonl_sha256"]

    cc_hash = hashlib.sha256()
    row_counts, nnz_counts, rhs_counts = {"x": 0, "y": 0}, {"x": 0, "y": 0}, {"x": 0, "y": 0}
    rows, previous_key = 0, None
    for raw, rec in iter_jsonl_gzip(cc_payload):
        assert rec["row_id"] == rows
        op = rec["operator"]
        assert op in row_counts and rec["field"] == "F5"
        assert 0 <= rec["rhs"] < 5
        T, S = rec["target_cell"], rec["source_cell"]
        assert len(T) == len(S) == 2 and T[0] >= S[0] and T[1] >= S[1]
        key = (0 if op == "x" else 1, tuple(T), tuple(S), rec["target_coordinate"], rec["source_coordinate"])
        assert previous_key is None or previous_key <= key
        previous_key = key
        pairs = rec["coefficients"]
        ids = [p[0] for p in pairs]
        assert ids == sorted(set(ids))
        assert all(isinstance(cid, int) and 0 <= cid < columns and isinstance(v, int) and 1 <= v < 5 for cid, v in pairs)
        row_counts[op] += 1
        nnz_counts[op] += len(pairs)
        rhs_counts[op] += bool(rec["rhs"])
        cc_hash.update(raw)
        rows += 1
    assert rows == ccm["scalar_rows"] == 1629156
    assert row_counts == {k: v["scalar_rows"] for k, v in ccm["per_operator"].items()}
    assert nnz_counts == {k: v["coefficient_nonzeros"] for k, v in ccm["per_operator"].items()}
    assert rhs_counts == {k: v["nonzero_rhs_rows"] for k, v in ccm["per_operator"].items()}
    assert sum(nnz_counts.values()) == ccm["coefficient_nonzeros"]
    assert sum(rhs_counts.values()) == ccm["nonzero_rhs_rows"]
    assert cc_hash.hexdigest() == ccm["uncompressed_jsonl_sha256"]

    cert = {
        "stage": "583-CD-input-audit", "status": "passed", "field": "F5",
        "source_input_sha256": cbm["source_input_sha256"],
        "column_count": columns, "equation_rows": rows,
        "rows_by_operator": row_counts, "coefficient_nonzeros_by_operator": nnz_counts,
        "nonzero_rhs_rows_by_operator": rhs_counts,
        "total_coefficient_nonzeros": sum(nnz_counts.values()),
        "total_nonzero_rhs_rows": sum(rhs_counts.values()),
        "columns_artifact_zip_sha256": cb_zip_sha, "equations_artifact_zip_sha256": cc_zip_sha,
        "columns_compressed_jsonl_sha256": cbm["compressed_jsonl_sha256"],
        "equations_compressed_jsonl_sha256": ccm["compressed_jsonl_sha256"],
        "columns_uncompressed_jsonl_sha256": cb_hash.hexdigest(),
        "equations_uncompressed_jsonl_sha256": cc_hash.hexdigest(),
        "checks": ["gzip integrity", "JSONL framing and parsing", "sequential unique column IDs",
                   "sequential equation row IDs", "shared X/Y column namespace", "F5 coefficient and RHS ranges",
                   "sorted unique row coefficients", "column-reference bounds", "equation ordering", "manifest counts and hashes"],
        "scope_limit": "Input integrity and structural consistency only; no row reduction, rank, consistency of the linear system, nullity, or solution-space conclusion."
    }
    output.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return cert

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--columns-zip", type=Path, required=True)
    p.add_argument("--equations-zip", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    print(json.dumps(audit(a.columns_zip, a.equations_zip, a.output), sort_keys=True))
