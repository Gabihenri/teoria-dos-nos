#!/usr/bin/env python3
"""Stage 583-CM: structural rank via maximum bipartite matching."""
import argparse,gzip,hashlib,json
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--equations",type=Path,required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    a=p.parse_args()
    manifest=json.loads(a.equations.with_name(a.equations.name.replace(".jsonl.gz",".manifest.json")).read_text())
    compressed=a.equations.read_bytes()
    assert hashlib.sha256(compressed).hexdigest()==manifest["compressed_jsonl_sha256"]
    m=manifest["scalar_rows"];n=manifest["global_shared_columns"];nnz=manifest["coefficient_nonzeros"]
    row_idx=np.empty(nnz,dtype=np.int32);col_idx=np.empty(nnz,dtype=np.int32)
    pos=0;row_count=0
    with gzip.open(a.equations,"rt",encoding="utf-8") as f:
        for row_count,line in enumerate(f,1):
            r=json.loads(line);coeff=r["coefficients"];k=len(coeff)
            if k:
                row_idx[pos:pos+k]=row_count-1
                col_idx[pos:pos+k]=[c for c,v in coeff]
                pos+=k
    assert row_count==m and pos==nnz
    assert col_idx.min()>=0 and col_idx.max()<n
    graph=csr_matrix((np.ones(nnz,dtype=np.int8),(row_idx,col_idx)),shape=(m,n),dtype=np.int8)
    graph.sum_duplicates();graph.eliminate_zeros()
    assert graph.nnz==nnz
    matching=maximum_bipartite_matching(graph,perm_type="row")
    structural_rank=int(np.count_nonzero(matching>=0))
    isolated=int(n-np.unique(col_idx).size)
    numeric_rank=695304
    assert structural_rank>=numeric_rank and isolated==4350
    result={"stage":"583-CM-structural-rank-bipartite-matching","field":"F5",
      "source_input_sha256":manifest["source_input_sha256"],"equations_compressed_sha256":manifest["compressed_jsonl_sha256"],
      "scalar_rows":m,"global_columns":n,"coefficient_nonzeros":nnz,
      "isolated_columns":isolated,"structural_rank":structural_rank,
      "structural_nullity_lower_bound":n-structural_rank,
      "verified_numeric_rank_over_F5":numeric_rank,"verified_numeric_nullity_over_F5":n-numeric_rank,
      "numeric_rank_deficit_below_structural_rank":structural_rank-numeric_rank,
      "matching_unmatched_columns":n-structural_rank,
      "interpretation":"Structural rank is the maximum matching cardinality in the row-column incidence graph. It is an upper bound on matrix rank over any field. The difference between structural rank and the verified F5 rank measures dependencies not forced by the zero/nonzero pattern alone; it does not identify their algebraic or geometric cause.",
      "scope_limit":"Maximum matching is a combinatorial structural-rank computation. It is not a nullspace basis, does not prove nonlinear conjugacy, and does not classify the algebraic dependencies."
    }
    a.output_dir.mkdir(parents=True,exist_ok=True)
    (a.output_dir/"borromean_stage583cm_posto_estrutural_matching_f5.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__":main()
