#!/usr/bin/env python3
"""Stage 583-CN: connected components of the original bipartite incidence graph."""
import argparse,gzip,hashlib,json
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--equations",type=Path,required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    a=p.parse_args()
    manifest=json.loads(a.equations.with_name(a.equations.name.replace(".jsonl.gz",".manifest.json")).read_text())
    compressed=a.equations.read_bytes()
    assert hashlib.sha256(compressed).hexdigest()==manifest["compressed_jsonl_sha256"]
    m=manifest["scalar_rows"];n=manifest["global_shared_columns"];nnz=manifest["coefficient_nonzeros"]
    ri=np.empty(nnz,dtype=np.int32);ci=np.empty(nnz,dtype=np.int32)
    pos=0;rows=0
    with gzip.open(a.equations,"rt",encoding="utf-8") as f:
        for rows,line in enumerate(f,1):
            coeff=json.loads(line)["coefficients"];k=len(coeff)
            if k:
                ri[pos:pos+k]=rows-1
                ci[pos:pos+k]=[c for c,v in coeff]
                pos+=k
    assert rows==m and pos==nnz and ci.min()>=0 and ci.max()<n
    # One undirected bipartite graph: row vertices [0,m), column vertices [m,m+n).
    u=ri.astype(np.int64);v=m+ci.astype(np.int64)
    adj=csr_matrix((np.ones(2*nnz,dtype=np.int8),
       (np.concatenate([u,v]),np.concatenate([v,u]))),shape=(m+n,m+n))
    adj.sum_duplicates();adj.eliminate_zeros()
    assert adj.nnz==2*nnz
    count,labels=connected_components(adj,directed=False,return_labels=True)
    row_labels=labels[:m];col_labels=labels[m:]
    row_counts=np.bincount(row_labels,minlength=count)
    col_counts=np.bincount(col_labels,minlength=count)
    edge_counts=np.bincount(row_labels[ri],minlength=count) if False else np.bincount(labels[ri],minlength=count)
    # Every edge is counted once by its row endpoint.
    assert int(edge_counts.sum())==nnz
    active=np.flatnonzero((row_counts+col_counts)>0)
    records=[]
    for k in active:
        records.append({"component_id":int(k),"rows":int(row_counts[k]),"columns":int(col_counts[k]),
          "vertices":int(row_counts[k]+col_counts[k]),"edges":int(edge_counts[k])})
    records.sort(key=lambda x:(-x["vertices"],-x["edges"],x["component_id"]))
    isolated_cols=int(np.count_nonzero(col_counts==1 and row_counts==0)) if False else int(np.count_nonzero((col_counts==1)&(row_counts==0)))
    isolated_rows=int(np.count_nonzero((row_counts==1)&(col_counts==0)))
    assert isolated_cols==4350 and isolated_rows==0
    assert len(records)==count
    result={"stage":"583-CN-bipartite-incidence-connected-components","field":"F5",
      "source_input_sha256":manifest["source_input_sha256"],"equations_compressed_sha256":manifest["compressed_jsonl_sha256"],
      "scalar_rows":m,"global_columns":n,"coefficient_nonzeros":nnz,"component_count":int(count),
      "isolated_column_components":isolated_cols,"isolated_row_components":isolated_rows,
      "nontrivial_component_count":int(count-isolated_cols-isolated_rows),
      "largest_components":records[:100],
      "component_size_histogram_vertices":{str(int(k)):int(v) for k,v in zip(*np.unique([r["vertices"] for r in records],return_counts=True))},
      "largest_component_rows":records[0]["rows"],"largest_component_columns":records[0]["columns"],
      "largest_component_edges":records[0]["edges"],
      "interpretation":"Connected components give a simultaneous row/column permutation into independent rectangular blocks. The 4,350 isolated columns are singleton components. Components of size greater than one are independent incidence blocks, but their algebraic ranks still require exact coefficient-aware computation.",
      "scope_limit":"This is a decomposition of the bipartite zero/nonzero pattern only. It does not compute component-wise F5 ranks, explain the 56,514 algebraic rank deficit, or establish nonlinear conjugacy."
    }
    a.output_dir.mkdir(parents=True,exist_ok=True)
    (a.output_dir/"borromean_stage583cn_componentes_grafo_bipartido_f5.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__":main()
