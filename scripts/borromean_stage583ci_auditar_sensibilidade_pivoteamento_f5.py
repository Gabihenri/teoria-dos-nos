#!/usr/bin/env python3
"""Audit the overlap and displacement profile of Stage 583-CH free-coordinate charts."""
import argparse,gzip,hashlib,io,json,zipfile
from pathlib import Path

def read_archive(path):
    if path.is_dir():
        summary=json.loads((path/"borromean_stage583ch_classificacao_colunas_livres_f5.json").read_text())
        get_bytes=lambda name:(path/name).read_bytes()
    else:
        with zipfile.ZipFile(path) as z:
            members={n:z.read(n) for n in z.namelist()}
        summary=json.loads(members["borromean_stage583ch_classificacao_colunas_livres_f5.json"])
        get_bytes=lambda name:members[name]
    sets={}
    for order in ("ascending","descending"):
        name=summary["orders"][order]["free_columns_jsonl_gzip"]
        raw=get_bytes(name)
        rows=[json.loads(line) for line in gzip.decompress(raw).splitlines()]
        assert len(rows)==summary["orders"][order]["nullity"]
        assert [r["column_id"] for r in rows]==sorted(r["column_id"] for r in rows)
        sets[order]={r["column_id"]:tuple(r["displacement"]) for r in rows}
        digest=hashlib.sha256(b"".join((json.dumps({"column_id":r["column_id"],"displacement":r["displacement"]},sort_keys=True,separators=(",",":"))+"\n").encode() for r in rows)).hexdigest()
        assert digest==summary["orders"][order]["free_columns_uncompressed_sha256"]
    return summary,sets

def counts(mapping):
    out={}
    for d in mapping.values():
        k=f"{d[0]},{d[1]}";out[k]=out.get(k,0)+1
    return dict(sorted(out.items()))

def main():
    p=argparse.ArgumentParser();p.add_argument("--artifact",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    s,sets=read_archive(a.artifact);asc,desc=sets["ascending"],sets["descending"]
    A,D=set(asc),set(desc);common=A&D;onlyA=A-D;onlyD=D-A
    assert len(A)==len(D)==96372 and len(common)==14496 and len(onlyA)==len(onlyD)==81876
    common_map={i:asc[i] for i in common}
    onlyA_map={i:asc[i] for i in onlyA};onlyD_map={i:desc[i] for i in onlyD}
    cert={"stage":"583-CI-pivot-order-sensitivity-audit","field":"F5","source_equations_sha256":s["equations_sha256"],
      "source_column_catalogue_sha256":s["columns_catalogue_sha256"],"source_input_sha256":s["source_input_sha256"],
      "global_nullity":96372,"ascending_free_coordinates":len(A),"descending_free_coordinates":len(D),
      "intersection_count":len(common),"ascending_only_count":len(onlyA),"descending_only_count":len(onlyD),
      "intersection_by_displacement":counts(common_map),"ascending_only_by_displacement":counts(onlyA_map),
      "descending_only_by_displacement":counts(onlyD_map),
      "symmetric_difference_count":len(A^D),
      "interpretation":"The two deterministic pivot orders select different free-coordinate charts: only 14,496 IDs coincide, while 81,876 IDs are exclusive to each order. This is pivot-order dependence of coordinate choices, not evidence that the kernel itself changes. The invariant nullity remains 96,372.",
      "scope_limit":"Compares coordinate charts selected by two pivot orders. It does not construct a canonical basis, identify invariant geometric subspaces, or prove nonlinear conjugacy."}
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(cert,indent=2,sort_keys=True)+"\n");print(json.dumps(cert,sort_keys=True))
if __name__=="__main__":main()
