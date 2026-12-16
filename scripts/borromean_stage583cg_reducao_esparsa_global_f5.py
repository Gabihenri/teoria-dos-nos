#!/usr/bin/env python3
"""Exact global sparse Gaussian elimination over F5 with two pivot orders."""
import argparse, gzip, hashlib, heapq, io, json, zipfile, time, gc
from pathlib import Path

def load_input(equations_gzip=None, manifest_path=None, equations_zip=None):
    if equations_zip:
        with zipfile.ZipFile(equations_zip) as z:
            data=z.read(next(n for n in z.namelist() if n.endswith(".jsonl.gz")))
            manifest=json.loads(z.read(next(n for n in z.namelist() if n.endswith(".manifest.json"))))
    else:
        data=equations_gzip.read_bytes();manifest=json.loads(manifest_path.read_text())
    assert hashlib.sha256(data).hexdigest()==manifest["compressed_jsonl_sha256"]
    return data,manifest

def reduce(data,manifest,descending=False):
    rows={};col_rows={};row_total=zero_rows=initial_nnz=rhs_nonzero=0
    with gzip.GzipFile(fileobj=io.BytesIO(data)) as f:
        for line in f:
            r=json.loads(line);row_total+=1
            if not r["coefficients"]:
                zero_rows+=1;assert r["rhs"]==0;continue
            rid=r["row_id"];d={cid:v for cid,v in r["coefficients"]};rows[rid]=[d,r["rhs"]];initial_nnz+=len(d);rhs_nonzero+=bool(r["rhs"])
            for c in d:col_rows.setdefault(c,set()).add(rid)
    nr=manifest["scalar_rows"];nc=manifest["global_shared_columns"]
    assert row_total==nr and len(rows)==1026774 and len(col_rows)==787326 and initial_nnz==manifest["coefficient_nonzeros"]
    heap=[(len(s),-c if descending else c) for c,s in col_rows.items()];heapq.heapify(heap)
    pivots=dependent=eliminations=scalar_updates=0;contr=[];active_nnz=initial_nnz;peak=active_nnz;ph=hashlib.sha256();start=time.time()
    while heap:
        while heap:
            deg,k=heapq.heappop(heap);c=-k if descending else k
            if c in col_rows and len(col_rows[c])==deg and deg>0:break
        else:break
        rids=col_rows[c];pr=min(rids,key=lambda rid:(len(rows[rid][0]),-rid if descending else rid));pd,prhs=rows.pop(pr);active_nnz-=len(pd);inv=pow(pd[c],-1,5)
        if inv!=1:pd={j:v*inv%5 for j,v in pd.items() if v*inv%5};prhs=prhs*inv%5
        pivots+=1;ph.update(f"{c},{pr}\n".encode());others=list(rids)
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
                scalar_updates+=1;nv=(rd.get(j,0)-factor*v)%5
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
                if rows[rid][1]:contr.append({"row_id":rid,"rhs":rows[rid][1],"pivot_count":pivots})
                else:dependent+=1
                del rows[rid]
        peak=max(peak,active_nnz)
        if contr:break
    for rid,(d,rhs) in list(rows.items()):
        if d:raise AssertionError("nonzero residual row after pivot exhaustion")
        if rhs:contr.append({"row_id":rid,"rhs":rhs,"pivot_count":pivots})
        else:dependent+=1
    return {"pivot_order":"descending" if descending else "ascending","rank":pivots,"dependent_nonzero_rows":dependent,"contradictions":contr,
      "active_free_columns":787326-pivots,"isolated_columns":4350,"global_nullity":nc-pivots,
      "zero_coefficient_rows":zero_rows,"peak_active_nonzeros":peak,"row_eliminations":eliminations,
      "scalar_updates":scalar_updates,"pivot_sequence_sha256":ph.hexdigest(),"elapsed_seconds":round(time.time()-start,3)}

def main():
    p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True)
    g.add_argument("--equations-zip",type=Path);g.add_argument("--equations-gzip",type=Path)
    p.add_argument("--manifest",type=Path);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    if a.equations_gzip and not a.manifest:p.error("--manifest is required with --equations-gzip")
    data,m=load_input(a.equations_gzip,a.manifest,a.equations_zip)
    asc=reduce(data,m,False);gc.collect();desc=reduce(data,m,True)
    assert asc["rank"]==desc["rank"]==695304
    assert asc["global_nullity"]==desc["global_nullity"]==96372
    assert asc["dependent_nonzero_rows"]==desc["dependent_nonzero_rows"]==331470
    assert not asc["contradictions"] and not desc["contradictions"]
    cert={"stage":"583-CG-global-sparse-reduction","status":"passed","field":"F5","source_input_sha256":m["source_input_sha256"],
      "equations_uncompressed_sha256":m["uncompressed_jsonl_sha256"],"equations_compressed_sha256":m["compressed_jsonl_sha256"],
      "total_columns":m["global_shared_columns"],"total_rows":m["scalar_rows"],"coefficient_nonzeros":m["coefficient_nonzeros"],
      "ascending_tie_break":asc,"descending_tie_break":desc,"global_rank":asc["rank"],"global_nullity":asc["global_nullity"],
      "consistency":"consistent: both exact reductions produced no contradictory zero row",
      "scope_limit":"Exact rank and consistency of the full exported linear system over F5 only; no nonlinear conjugacy conclusion."}
    a.output.write_text(json.dumps(cert,indent=2,sort_keys=True)+"\n");print(json.dumps(cert,sort_keys=True))
if __name__=="__main__":main()
