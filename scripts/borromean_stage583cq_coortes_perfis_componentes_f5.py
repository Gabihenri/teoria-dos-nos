#!/usr/bin/env python3
"""Stage 583-CQ: repeated exact rank-profile cohorts across incidence components."""
import argparse,gzip,hashlib,heapq,io,json,time,gc
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components,maximum_bipartite_matching

def load_graph(data,m,n,nnz):
    ri=np.empty(nnz,dtype=np.int32);ci=np.empty(nnz,dtype=np.int32);pos=0;row_total=0;nonempty=0
    with gzip.GzipFile(fileobj=io.BytesIO(data)) as f:
        for row_total,line in enumerate(f,1):
            coeff=json.loads(line)["coefficients"];k=len(coeff)
            if k:
                ri[pos:pos+k]=row_total-1;ci[pos:pos+k]=[x[0] for x in coeff];pos+=k;nonempty+=1
    assert row_total==m and pos==nnz
    u=ri.astype(np.int64);v=m+ci.astype(np.int64)
    adj=csr_matrix((np.ones(2*nnz,dtype=np.int8),(np.concatenate([u,v]),np.concatenate([v,u]))),shape=(m+n,m+n))
    adj.sum_duplicates();adj.eliminate_zeros();assert adj.nnz==2*nnz
    ncomp,labels=connected_components(adj,directed=False,return_labels=True)
    col_comp=labels[m:].copy()
    row_counts=np.bincount(labels[:m],minlength=ncomp)
    col_counts=np.bincount(col_comp,minlength=ncomp)
    edge_counts=np.bincount(labels[ri],minlength=ncomp)
    graph=csr_matrix((np.ones(nnz,dtype=np.int8),(ri,ci)),shape=(m,n),dtype=np.int8)
    graph.sum_duplicates();graph.eliminate_zeros();assert graph.nnz==nnz
    match=maximum_bipartite_matching(graph,perm_type="row")
    matched=np.flatnonzero(match>=0)
    structural=np.bincount(col_comp[matched],minlength=ncomp)
    assert int(structural.sum())==751818
    del adj,graph,match,matched,labels,ri,ci,u,v
    gc.collect()
    return ncomp,col_comp,row_counts,col_counts,edge_counts,structural,nonempty

def reduce_by_component(data,m,n,nnz,col_comp,ncomp,descending):
    rows={};col_rows={};total=zero_rows=initial_nnz=0
    with gzip.GzipFile(fileobj=io.BytesIO(data)) as f:
        for line in f:
            r=json.loads(line);total+=1;coeff=r["coefficients"]
            if not coeff:
                zero_rows+=1
                if r["rhs"]: raise AssertionError("contradictory zero input row")
                continue
            rid=r["row_id"];d={cid:v for cid,v in coeff}
            rows[rid]=[d,r["rhs"]];initial_nnz+=len(d)
            for c in d:col_rows.setdefault(c,set()).add(rid)
    assert total==m and initial_nnz==nnz and len(col_rows)==787326
    heap=[(len(s),-c if descending else c) for c,s in col_rows.items()];heapq.heapify(heap)
    ranks=np.zeros(ncomp,dtype=np.int64);dependent=eliminations=updates=0;contr=[];active_nnz=initial_nnz
    while heap:
        while heap:
            deg,k=heapq.heappop(heap);c=-k if descending else k
            if c in col_rows and len(col_rows[c])==deg and deg>0:break
        else:break
        rids=col_rows[c];pr=min(rids,key=lambda rid:(len(rows[rid][0]),-rid if descending else rid))
        pd,prhs=rows.pop(pr);active_nnz-=len(pd);inv=pow(pd[c],-1,5)
        if inv!=1:
            pd={j:v*inv%5 for j,v in pd.items() if v*inv%5};prhs=prhs*inv%5
        ranks[col_comp[c]]+=1
        others=list(rids)
        for j in list(pd):
            s=col_rows[j];s.discard(pr)
            if s:heapq.heappush(heap,(len(s),-j if descending else j))
            else:del col_rows[j]
        for rid in others:
            if rid==pr:continue
            rd,rhs=rows[rid];factor=rd.get(c,0)
            if not factor:continue
            eliminations+=1;old=set(rd);old_nnz=len(rd)
            for j,v in pd.items():
                updates+=1;nv=(rd.get(j,0)-factor*v)%5
                if nv:rd[j]=nv
                else:rd.pop(j,None)
            rows[rid][1]=(rhs-factor*prhs)%5;new=set(rd);active_nnz+=len(new)-old_nnz
            for j in old-new:
                if j in col_rows:
                    s=col_rows[j];s.discard(rid)
                    if s:heapq.heappush(heap,(len(s),-j if descending else j))
                    else:del col_rows[j]
            for j in new-old:col_rows.setdefault(j,set()).add(rid);heapq.heappush(heap,(len(col_rows[j]),-j if descending else j))
            if not rd:
                if rows[rid][1]:contr.append({"row_id":rid,"rhs":rows[rid][1]})
                else:dependent+=1
                del rows[rid]
        if contr:break
    for rid,(d,rhs) in rows.items():
        if d:raise AssertionError("nonzero residual row after pivot exhaustion")
        if rhs:contr.append({"row_id":rid,"rhs":rhs})
        else:dependent+=1
    return ranks,{"rank":int(ranks.sum()),"zero_rows":zero_rows,"dependent_nonzero_rows":dependent,
      "eliminations":eliminations,"scalar_updates":updates,"contradictions":contr}

def main():
    p=argparse.ArgumentParser();p.add_argument("--equations",type=Path,required=True);p.add_argument("--output-dir",type=Path,required=True);a=p.parse_args()
    manifest=json.loads(a.equations.with_name(a.equations.name.replace(".jsonl.gz",".manifest.json")).read_text())
    data=a.equations.read_bytes();assert hashlib.sha256(data).hexdigest()==manifest["compressed_jsonl_sha256"]
    m=manifest["scalar_rows"];n=manifest["global_shared_columns"];nnz=manifest["coefficient_nonzeros"]
    ncomp,col_comp,row_counts,col_counts,edge_counts,structural,nonempty=load_graph(data,m,n,nnz)
    start=time.time();asc,asc_stats=reduce_by_component(data,m,n,nnz,col_comp,ncomp,False)
    gc.collect();desc,desc_stats=reduce_by_component(data,m,n,nnz,col_comp,ncomp,True)
    assert np.array_equal(asc,desc) and int(asc.sum())==695304
    assert not asc_stats["contradictions"] and not desc_stats["contradictions"]
    assert int((structural-asc).sum())==56514 and np.all(structural>=asc)
    records=[]
    for k in range(ncomp):
        if row_counts[k]+col_counts[k]>1:
            records.append({"component_id":k,"rows":int(row_counts[k]),"columns":int(col_counts[k]),
              "structural_rank":int(structural[k]),"numeric_rank_f5":int(asc[k]),
              "structural_nullity":int(col_counts[k]-structural[k]),
              "edges":int(edge_counts[k]),
              "algebraic_rank_deficit":int(structural[k]-asc[k])})
    records.sort(key=lambda x:(-x["algebraic_rank_deficit"],-x["numeric_rank_f5"],x["component_id"]))
    deficits=[x["algebraic_rank_deficit"] for x in records]
    from collections import Counter
    profiles=Counter((x["rows"],x["columns"],x["edges"],x["structural_rank"],x["numeric_rank_f5"],x["structural_nullity"],x["algebraic_rank_deficit"]) for x in records)
    profile_rows=[{"rows":k[0],"columns":k[1],"edges":k[2],"structural_rank":k[3],"numeric_rank_f5":k[4],"structural_nullity":k[5],"algebraic_rank_deficit":k[6],"component_count":v} for k,v in sorted(profiles.items(),key=lambda kv:(-kv[1],kv[0]))]
    result={"stage":"583-CQ-repeated-component-rank-profile-cohorts","status":"passed","field":"F5",
      "source_input_sha256":manifest["source_input_sha256"],"equations_compressed_sha256":manifest["compressed_jsonl_sha256"],
      "scalar_rows":m,"global_columns":n,"coefficient_nonzeros":nnz,"nonempty_rows":nonempty,
      "component_count":int(ncomp),"nontrivial_component_count":len(records),
      "isolated_rows":int(np.count_nonzero((row_counts==1)&(col_counts==0))),
      "isolated_columns":int(np.count_nonzero((row_counts==0)&(col_counts==1))),
      "global_structural_rank":int(structural.sum()),"global_numeric_rank_f5":int(asc.sum()),
      "global_algebraic_rank_deficit":int((structural-asc).sum()),
      "component_rank_vectors_equal_for_two_pivot_orders":True,
      "ascending_reduction":asc_stats,"descending_reduction":desc_stats,
      "algebraic_deficit_histogram_by_component":{str(int(k)):int(v) for k,v in zip(*np.unique(deficits,return_counts=True))},
      "distinct_exact_component_profiles":len(profile_rows),
      "repeated_profile_count":sum(1 for x in profile_rows if x["component_count"]>1),
      "profile_component_coverage":sum(x["component_count"] for x in profile_rows),
      "exact_component_profile_histogram":profile_rows,
      "largest_algebraic_deficit_components":records[:100],
      "elapsed_seconds":round(time.time()-start,3),
      "interpretation":"The exact F5 rank was computed by two deterministic sparse Gaussian eliminations. Pivot columns were assigned to their incidence components; equality of both component rank vectors verifies the allocation is independent of these two pivot tie-break orders. The exact profile (rows, columns, edges, structural rank, numeric F5 rank, structural nullity, and algebraic deficit) is grouped into repeated cohorts. Equal profiles are not asserted to be graph-isomorphic.",
      "scope_limit":"Exact linear algebra on the exported matrix over F5 only; no canonical kernel basis or nonlinear conjugacy is established."
    }
    a.output_dir.mkdir(parents=True,exist_ok=True)
    (a.output_dir/"borromean_stage583cq_coortes_perfis_componentes_f5.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__":main()
