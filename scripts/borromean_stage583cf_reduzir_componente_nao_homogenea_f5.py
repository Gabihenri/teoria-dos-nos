#!/usr/bin/env python3
"""Exact F5 elimination of the unique inhomogeneous component, two pivot orders."""
import argparse, gzip, hashlib, heapq, io, json, zipfile
from array import array
from pathlib import Path

def load(zip_path):
    with zipfile.ZipFile(zip_path) as z:
        data=z.read(next(n for n in z.namelist() if n.endswith(".jsonl.gz")))
        manifest=json.loads(z.read(next(n for n in z.namelist() if n.endswith(".manifest.json"))))
    assert hashlib.sha256(data).hexdigest()==manifest["compressed_jsonl_sha256"]
    return data,manifest

def build_component(data,nrows,ncols):
    parent=array("i",range(nrows+ncols)); size=array("i",[1])*(nrows+ncols)
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]];x=parent[x]
        return x
    def union(x,y):
        x=find(x);y=find(y)
        if x==y:return
        if size[x]<size[y]:x,y=y,x
        parent[y]=x;size[x]+=size[y]
    row_count=0
    with gzip.GzipFile(fileobj=io.BytesIO(data)) as f:
        for raw in f:
            r=json.loads(raw); assert r["row_id"]==row_count
            if r["coefficients"]:
                for cid,v in r["coefficients"]: union(row_count,nrows+cid)
            row_count+=1
    assert row_count==nrows
    rhs_roots=set()
    with gzip.GzipFile(fileobj=io.BytesIO(data)) as f:
        for raw in f:
            r=json.loads(raw)
            if r["rhs"]: rhs_roots.add(find(r["row_id"]))
    assert len(rhs_roots)==1
    target=next(iter(rhs_roots)); rows={}
    with gzip.GzipFile(fileobj=io.BytesIO(data)) as f:
        for raw in f:
            r=json.loads(raw)
            if r["coefficients"] and find(r["row_id"])==target:
                rows[r["row_id"]]=[{cid:v for cid,v in r["coefficients"]},r["rhs"]]
    cols={c for d,b in rows.values() for c in d}
    assert (len(rows),len(cols),sum(len(d) for d,b in rows.values()))==(59950,49281,240468)
    return rows

def reduce(rows0,descending=False):
    rows={rid:[dict(d),rhs] for rid,(d,rhs) in rows0.items()}
    col_rows={}
    for rid,(d,rhs) in rows.items():
        for c in d: col_rows.setdefault(c,set()).add(rid)
    key=lambda c:-c if descending else c
    heap=[(len(rs),key(c)) for c,rs in col_rows.items()];heapq.heapify(heap)
    pivots=dependent=eliminations=scalar_updates=0;contradictions=[]
    active_nnz=sum(len(d) for d,rhs in rows.values());peak_nnz=active_nnz;pivot_hash=hashlib.sha256()
    while heap:
        while heap:
            deg,k=heapq.heappop(heap);c=-k if descending else k
            if c in col_rows and len(col_rows[c])==deg and deg>0:break
        else:break
        rids=col_rows[c]
        pivot_row=min(rids,key=lambda rid:(len(rows[rid][0]),-rid if descending else rid))
        pd,prhs=rows.pop(pivot_row);active_nnz-=len(pd);inv=pow(pd[c],-1,5)
        if inv!=1:
            pd={j:(v*inv)%5 for j,v in pd.items() if (v*inv)%5};prhs=(prhs*inv)%5
        pivot_hash.update(f"{c},{pivot_row}\n".encode());pivots+=1
        others=list(rids)
        for j in list(pd):
            s=col_rows[j];s.discard(pivot_row)
            if s:heapq.heappush(heap,(len(s),key(j)))
            else:del col_rows[j]
        for rid in others:
            if rid==pivot_row:continue
            rd,rhs=rows[rid];factor=rd.get(c,0)
            if not factor:continue
            eliminations+=1;old=set(rd);old_nnz=len(rd)
            for j,v in pd.items():
                scalar_updates+=1;nv=(rd.get(j,0)-factor*v)%5
                if nv:rd[j]=nv
                else:rd.pop(j,None)
            rows[rid][1]=(rhs-factor*prhs)%5
            new=set(rd);active_nnz+=len(new)-old_nnz
            for j in old-new:
                if j in col_rows:
                    s=col_rows[j];s.discard(rid)
                    if s:heapq.heappush(heap,(len(s),key(j)))
                    else:del col_rows[j]
            for j in new-old:
                col_rows.setdefault(j,set()).add(rid);heapq.heappush(heap,(len(col_rows[j]),key(j)))
            if not rd:
                if rows[rid][1]:contradictions.append({"row_id":rid,"rhs":rows[rid][1],"pivot_count":pivots})
                else:dependent+=1
                del rows[rid]
        peak_nnz=max(peak_nnz,active_nnz)
        if contradictions:break
    for rid,(d,rhs) in list(rows.items()):
        if d:raise AssertionError("nonzero residual row after pivot exhaustion")
        if rhs:contradictions.append({"row_id":rid,"rhs":rhs,"pivot_count":pivots})
        else:dependent+=1
    return {"pivots":pivots,"dependent_zero_rows":dependent,"contradictions":contradictions,
            "free_columns":49281-pivots,"remaining_rows_after_reduction":len(rows),
            "remaining_active_columns":len(col_rows),"peak_active_nonzeros":peak_nnz,
            "row_eliminations":eliminations,"scalar_updates":scalar_updates,
            "pivot_sequence_sha256":pivot_hash.hexdigest()}

def main():
    p=argparse.ArgumentParser();p.add_argument("--equations-zip",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    data,manifest=load(a.equations_zip)
    rows=build_component(data,manifest["scalar_rows"],manifest["global_shared_columns"])
    first=reduce(rows,False);second=reduce(rows,True)
    assert first["pivots"]==second["pivots"]==42079
    assert first["free_columns"]==second["free_columns"]==7202
    assert first["dependent_zero_rows"]==second["dependent_zero_rows"]==17871
    assert not first["contradictions"] and not second["contradictions"]
    cert={"stage":"583-CF-inhomogeneous-component-reduction","field":"F5","component_min_row_id":82664,
          "component_rows":len(rows),"component_columns":49281,"component_nonzeros":240468,
          "method":"Sparse exact Gaussian elimination with dynamic minimum-column-degree pivoting; two opposite deterministic tie-break orders.",
          "ascending_tie_break":first,"descending_tie_break":second,
          "rank_of_inhomogeneous_component":42079,"nullity_of_inhomogeneous_component":7202,
          "dependent_rows":17871,"consistency":"consistent: no zero-coefficient row with nonzero RHS in either reduction",
          "global_implication":"All other connected components are homogeneous; therefore the full exported linear system is consistent. Full global rank and nullity remain uncomputed.",
          "scope_limit":"Exact consistency and rank of the unique inhomogeneous component only; no full-system rank, full nullity, or nonlinear conjugacy conclusion."}
    a.output.write_text(json.dumps(cert,indent=2,sort_keys=True)+"\n");print(json.dumps(cert,sort_keys=True))
if __name__=="__main__":main()
