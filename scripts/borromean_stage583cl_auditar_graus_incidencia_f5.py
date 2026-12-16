#!/usr/bin/env python3
"""Stage 583-CL: inspect original sparse incidence degrees of pivot-stable IDs."""
import argparse,gzip,hashlib,json
from pathlib import Path

def rows(path):
    with gzip.open(path,"rt",encoding="utf-8") as f:
        for line in f: yield json.loads(line)

def chart(path,expected_hash):
    raw=gzip.decompress(path.read_bytes())
    assert hashlib.sha256(raw).hexdigest()==expected_hash
    result={}
    for line in raw.splitlines():
        r=json.loads(line);result[r["column_id"]]=tuple(r["displacement"])
    assert len(result)==96372
    return result

def hist(ids,degree):
    out={}
    for i in ids:
        k=str(degree[i]);out[k]=out.get(k,0)+1
    return dict(sorted(out.items(),key=lambda x:int(x[0])))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--equations",type=Path,required=True)
    p.add_argument("--ch-dir",type=Path,required=True)
    p.add_argument("--cj-dir",type=Path,required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    a=p.parse_args()
    ch=json.loads((a.ch_dir/"borromean_stage583ch_classificacao_colunas_livres_f5.json").read_text())
    cj=json.loads((a.cj_dir/"borromean_stage583cj_classificacao_pivoteamento_hash_f5.json").read_text())
    assert ch["source_input_sha256"]==cj["source_input_sha256"]
    assert ch["equations_sha256"]==cj["equations_sha256"]
    A=chart(a.ch_dir/ch["orders"]["ascending"]["free_columns_jsonl_gzip"],ch["orders"]["ascending"]["free_columns_uncompressed_sha256"])
    B=chart(a.ch_dir/ch["orders"]["descending"]["free_columns_jsonl_gzip"],ch["orders"]["descending"]["free_columns_uncompressed_sha256"])
    C=chart(a.cj_dir/cj["free_columns_file"],cj["free_columns_uncompressed_sha256"])
    SA,SB,SC=set(A),set(B),set(C);T=SA&SB&SC
    n=ch["global_columns"];degree=[0]*n;rows_count=nonzeros=0
    for r in rows(a.equations):
        rows_count+=1
        for col,val in r["coefficients"]:
            assert 0<=col<n and 1<=val<=4
            degree[col]+=1;nonzeros+=1
    assert rows_count==1629156 and nonzeros==2984225
    isolated={i for i,d in enumerate(degree) if d==0}
    assert len(isolated)==4350 and isolated.issubset(T)
    stable_nonisolated=T-isolated
    groups={"triple_intersection":T,"triple_nonisolated":stable_nonisolated,
      "ascending_only":SA-SB-SC,"descending_only":SB-SA-SC,"hash_only":SC-SA-SB,
      "isolated_all":isolated}
    result={"stage":"583-CL-original-incidence-degree-audit","field":"F5",
      "source_input_sha256":ch["source_input_sha256"],"equations_sha256":ch["equations_sha256"],
      "global_columns":n,"scalar_rows":rows_count,"coefficient_nonzeros":nonzeros,
      "isolated_column_count":len(isolated),"triple_intersection_count":len(T),
      "triple_nonisolated_count":len(stable_nonisolated),
      "degree_histograms":{k:hist(v,degree) for k,v in groups.items()},
      "interpretation":"These are degrees in the original coefficient-incidence bipartite graph, not pivot counts or linear rank. Original degree-zero columns are structurally unconstrained by the exported equations. Positive-degree columns common to three pivot charts are only algorithmically stable under the tested heuristics; their incidence degree alone does not prove a canonical nullspace direction.",
      "scope_limit":"No maximum matching, structural-rank theorem, canonical basis, or nonlinear conjugacy is established."}
    a.output_dir.mkdir(parents=True,exist_ok=True)
    (a.output_dir/"borromean_stage583cl_graus_incidencia_colunas_f5.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__":main()
