#!/usr/bin/env python3
"""Stage 583-CO: allocate global structural rank to incidence components."""
import argparse,gzip,hashlib,json
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components,maximum_bipartite_matching

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--equations",type=Path,required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    a=p.parse_args()
    manifest=json.loads(a.equations.with_name(a.equations.name.replace(".jsonl.gz",".manifest.json")).read_text())
    raw=a.equations.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==manifest["compressed_jsonl_sha256"]
    m=manifest["scalar_rows"];n=manifest["global_shared_columns"];nnz=manifest["coefficient_nonzeros"]
    ri=np.empty(nnz,dtype=np.int32);ci=np.empty(nnz,dtype=np.int32);pos=0;rows=0
    with gzip.open(a.equations,"rt",encoding="utf-8") as f:
        for rows,line in enumerate(f,1):
            coeff=json.loads(line)["coefficients"];k=len(coeff)
            if k:
                ri[pos:pos+k]=rows-1;ci[pos:pos+k]=[x[0] for x in coeff];pos+=k
    assert rows==m and pos==nnz
    u=ri.astype(np.int64);v=m+ci.astype(np.int64)
    adj=csr_matrix((np.ones(2*nnz,dtype=np.int8),(np.concatenate([u,v]),np.concatenate([v,u]))),shape=(m+n,m+n))
    adj.sum_duplicates();adj.eliminate_zeros();assert adj.nnz==2*nnz
    component_count,labels=connected_components(adj,directed=False,return_labels=True)
    row_labels=labels[:m];col_labels=labels[m:]
    row_counts=np.bincount(row_labels,minlength=component_count)
    col_counts=np.bincount(col_labels,minlength=component_count)
    graph=csr_matrix((np.ones(nnz,dtype=np.int8),(ri,ci)),shape=(m,n),dtype=np.int8)
    graph.sum_duplicates();graph.eliminate_zeros();assert graph.nnz==nnz
    matching=maximum_bipartite_matching(graph,perm_type="row")
    matched_columns=np.flatnonzero(matching>=0)
    matched_by_component=np.bincount(col_labels[matched_columns],minlength=component_count)
    structural_rank=int(matched_columns.size)
    assert structural_rank==751818 and int(matched_by_component.sum())==structural_rank
    blocks=[]
    for k in range(component_count):
        nr=int(row_counts[k]);nc=int(col_counts[k]);mr=int(matched_by_component[k])
        if nr+nc>1:
            blocks.append({"component_id":k,"rows":nr,"columns":nc,"structural_rank":mr,
              "structural_nullity":nc-mr,"vertices":nr+nc})
    blocks.sort(key=lambda x:(-x["structural_nullity"],-x["structural_rank"],x["component_id"]))
    assert sum(x["structural_rank"] for x in blocks)==structural_rank
    result={"stage":"583-CO-componentwise-structural-rank-allocation","field":"F5",
      "source_input_sha256":manifest["source_input_sha256"],"equations_compressed_sha256":manifest["compressed_jsonl_sha256"],
      "scalar_rows":m,"global_columns":n,"coefficient_nonzeros":nnz,"component_count":int(component_count),
      "nontrivial_component_count":len(blocks),"isolated_row_components":int(np.count_nonzero((row_counts==1)&(col_counts==0))),
      "isolated_column_components":int(np.count_nonzero((row_counts==0)&(col_counts==1))),
      "structural_rank_global":structural_rank,"structural_nullity_global":n-structural_rank,
      "component_structural_rank_sum":int(sum(x["structural_rank"] for x in blocks)),
      "largest_structural_nullity_blocks":blocks[:100],
      "structural_nullity_histogram_by_block":{str(int(k)):int(v) for k,v in zip(*np.unique([x["structural_nullity"] for x in blocks],return_counts=True))},
      "interpretation":"A single maximum matching on the whole disconnected bipartite graph is a disjoint union of maximum matchings on its connected components. Aggregating matched columns by component therefore allocates the global structural rank exactly across blocks without 40,709 separate matching calls.",
      "scope_limit":"This allocates structural rank only. It does not compute the coefficient-aware F5 rank of each block or distribute the 56,514 algebraic rank deficit."
    }
    a.output_dir.mkdir(parents=True,exist_ok=True)
    (a.output_dir/"borromean_stage583co_posto_estrutural_por_componente_f5.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__":main()
