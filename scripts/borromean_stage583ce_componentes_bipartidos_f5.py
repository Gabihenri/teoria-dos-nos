#!/usr/bin/env python3
"""Deterministic bipartite connected-component decomposition of Stage 583-CC."""
import argparse, gzip, hashlib, io, json, zipfile, collections
from array import array
from pathlib import Path

def load(path):
    with zipfile.ZipFile(path) as z:
        n=next(x for x in z.namelist() if x.endswith(".jsonl.gz"))
        m=next(x for x in z.namelist() if x.endswith(".manifest.json"))
        return z.read(n),json.loads(z.read(m))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--equations-zip",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    payload,manifest=load(a.equations_zip)
    assert hashlib.sha256(payload).hexdigest()==manifest["compressed_jsonl_sha256"]
    nr=manifest["scalar_rows"]; nc=manifest["global_shared_columns"]; total=nr+nc
    parent=array("i",range(total)); size=array("i",[1])*total
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]];x=parent[x]
        return x
    def union(x,y):
        x=find(x);y=find(y)
        if x==y:return
        if size[x]<size[y]:x,y=y,x
        parent[y]=x;size[x]+=size[y]
    raw_hash=hashlib.sha256(); rows=zero_rows=rhs_total=edge_total=0
    op_rows=collections.Counter()
    with gzip.GzipFile(fileobj=io.BytesIO(payload)) as f:
        for raw in f:
            r=json.loads(raw); assert r["row_id"]==rows
            if not r["coefficients"]:
                zero_rows+=1; assert r["rhs"]==0
            else:
                for cid,v in r["coefficients"]: union(rows,nr+cid)
            rhs_total+=bool(r["rhs"]);edge_total+=len(r["coefficients"]);op_rows[r["operator"]]+=bool(r["coefficients"])
            rows+=1;raw_hash.update(raw)
    assert rows==nr and raw_hash.hexdigest()==manifest["uncompressed_jsonl_sha256"]
    comps={}
    with gzip.GzipFile(fileobj=io.BytesIO(payload)) as f:
        for raw in f:
            r=json.loads(raw)
            if not r["coefficients"]:continue
            root=find(r["row_id"])
            q=comps.setdefault(root,{"rows":0,"columns":0,"edges":0,"rhs_nonzero_rows":0,"min_row":r["row_id"],"x_rows":0,"y_rows":0})
            q["rows"]+=1;q["edges"]+=len(r["coefficients"]);q["rhs_nonzero_rows"]+=bool(r["rhs"]);q["min_row"]=min(q["min_row"],r["row_id"]);q[f'{r["operator"]}_rows']+=1
    isolated=0
    for cid in range(nc):
        root=find(nr+cid)
        if size[root]>1:comps[root]["columns"]+=1
        else:isolated+=1
    assert isolated==4350 and zero_rows==602382 and rhs_total==manifest["nonzero_rhs_rows"] and edge_total==manifest["coefficient_nonzeros"]
    profiles=collections.Counter((q["rows"],q["columns"]) for q in comps.values())
    top=sorted(comps.values(),key=lambda q:(q["rows"]+q["columns"],q["edges"]),reverse=True)[:20]
    cert={
      "stage":"583-CE-bipartite-components","status":"profiled","field":"F5","equation_rows":nr,"column_count":nc,
      "zero_coefficient_rows_removed_from_graph":zero_rows,"isolated_columns":isolated,
      "nonzero_rows_in_components":sum(q["rows"] for q in comps.values()),"nonisolated_columns_in_components":sum(q["columns"] for q in comps.values()),
      "coefficient_edges":edge_total,"nonzero_rhs_rows":rhs_total,"component_count":len(comps),
      "components_with_rhs":sum(q["rhs_nonzero_rows"]>0 for q in comps.values()),
      "largest_components":top,
      "component_size_frequency_rows_cols":{f"{r},{c}":n for (r,c),n in sorted(profiles.items())},
      "operator_nonzero_rows":dict(op_rows),
      "method":"Union-find on the bipartite graph with row vertices and shared global column vertices; component identifier is the minimum row_id in that component.",
      "interpretation":"Each connected component is an independent linear subsystem after simultaneous row/column permutation. This graph decomposition does not compute component rank or consistency."
    }
    a.output.write_text(json.dumps(cert,indent=2,sort_keys=True)+"\n")
    print(json.dumps(cert,sort_keys=True))
if __name__=="__main__":main()
