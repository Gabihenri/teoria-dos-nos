#!/usr/bin/env python3
"""Stage 583-CK: compare three exact free-coordinate charts."""
import argparse,gzip,hashlib,json
from pathlib import Path

def load_jsonl(path,expected_hash):
    raw=gzip.decompress(path.read_bytes())
    assert hashlib.sha256(raw).hexdigest()==expected_hash
    rows=[json.loads(x) for x in raw.splitlines()]
    ids=[r["column_id"] for r in rows]
    assert ids==sorted(set(ids))
    return {r["column_id"]:tuple(r["displacement"]) for r in rows}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--ch-dir",type=Path,required=True)
    p.add_argument("--cj-dir",type=Path,required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    a=p.parse_args()
    ch=json.loads((a.ch_dir/"borromean_stage583ch_classificacao_colunas_livres_f5.json").read_text())
    cj=json.loads((a.cj_dir/"borromean_stage583cj_classificacao_pivoteamento_hash_f5.json").read_text())
    assert ch["source_input_sha256"]==cj["source_input_sha256"]
    assert ch["equations_sha256"]==cj["equations_sha256"]
    assert ch["columns_catalogue_sha256"]==cj["columns_catalogue_sha256"]
    sets={}
    for order in ("ascending","descending"):
        meta=ch["orders"][order]
        sets[order]=load_jsonl(a.ch_dir/meta["free_columns_jsonl_gzip"],meta["free_columns_uncompressed_sha256"])
    sets["hash"]=load_jsonl(a.cj_dir/cj["free_columns_file"],cj["free_columns_uncompressed_sha256"])
    assert all(len(s)==96372 for s in sets.values())
    A,B,C=(set(sets[k]) for k in ("ascending","descending","hash"))
    AB=A&B;AC=A&C;BC=B&C;ABC=A&B&C
    def dist(ids):
        out={}
        for i in ids:
            d=sets["ascending"][i];k=f"{d[0]},{d[1]}";out[k]=out.get(k,0)+1
        return dict(sorted(out.items()))
    triple=dist(ABC)
    assert len(AB)==14496 and len(AC)==31434 and len(BC)==32343 and len(ABC)==7829
    assert triple.get("4,4")==4350 and sum(triple.values())==7829
    result={
      "stage":"583-CK-three-pivot-chart-intersection","field":"F5",
      "source_input_sha256":ch["source_input_sha256"],"equations_sha256":ch["equations_sha256"],
      "columns_catalogue_sha256":ch["columns_catalogue_sha256"],
      "global_rank":695304,"global_nullity":96372,
      "pairwise_intersections":{"ascending_descending":len(AB),"ascending_hash":len(AC),"descending_hash":len(BC)},
      "triple_intersection":len(ABC),
      "triple_intersection_by_displacement":triple,
      "triple_intersection_nonisolated":len(ABC)-4350,
      "isolated_columns_shared_by_all":4350,
      "exclusive_to_each_chart":{"ascending":len(A-B-C),"descending":len(B-A-C),"hash":len(C-A-B)},
      "interpretation":"Three exact deterministic pivot heuristics share 7,829 free-column IDs. Of these, 4,350 are isolated columns at displacement (4,4), leaving 3,479 non-isolated IDs common to all three coordinate charts. This is stability under these three tested heuristics only, not a canonical basis or invariant geometric subspace.",
      "scope_limit":"Compares coordinate sets from three deterministic sparse pivot orders; does not compute a canonical nullspace basis or establish nonlinear conjugacy."
    }
    a.output_dir.mkdir(parents=True,exist_ok=True)
    (a.output_dir/"borromean_stage583ck_intersecao_tres_pivoteamentos_f5.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__":main()
