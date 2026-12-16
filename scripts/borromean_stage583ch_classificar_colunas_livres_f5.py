#!/usr/bin/env python3
"""Classify pivot/free gauge columns by displacement after exact Stage 583-CG reductions.

The workflow consumes extracted JSONL gzip files and their adjacent manifests.
"""
import argparse,gzip,hashlib,heapq,io,json,zipfile,time,gc
from pathlib import Path

def archive(path):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            data=z.read(next(n for n in z.namelist() if n.endswith(".jsonl.gz")))
            manifest=json.loads(z.read(next(n for n in z.namelist() if n.endswith(".manifest.json"))))
    else:
        data=path.read_bytes()
        manifest=json.loads(path.with_name(path.name.replace(".jsonl.gz",".manifest.json")).read_text())
    assert hashlib.sha256(data).hexdigest()==manifest["compressed_jsonl_sha256"]
    return data,manifest

def reduce(data,m,descending=False):
    rows={};col_rows={};count=zero=nnz=0
    with gzip.GzipFile(fileobj=io.BytesIO(data)) as f:
        for line in f:
            r=json.loads(line);count+=1
            if not r["coefficients"]:
                zero+=1;assert r["rhs"]==0;continue
            d={c:v for c,v in r["coefficients"]};rows[r["row_id"]]=[d,r["rhs"]];nnz+=len(d)
            for c in d:col_rows.setdefault(c,set()).add(r["row_id"])
    nc=m["global_shared_columns"]
    assert count==m["scalar_rows"] and nnz==m["coefficient_nonzeros"]
    heap=[(len(s),-c if descending else c) for c,s in col_rows.items()];heapq.heapify(heap)
    piv=[];dep=elim=updates=0;contr=[];active=nnz;peak=active
    while heap:
        while heap:
            deg,k=heapq.heappop(heap);c=-k if descending else k
            if c in col_rows and len(col_rows[c])==deg and deg:break
        else:break
        rids=col_rows[c];pr=min(rids,key=lambda r:(len(rows[r][0]),-r if descending else r))
        pd,prhs=rows.pop(pr);active-=len(pd);inv=pow(pd[c],-1,5)
        if inv!=1:pd={j:v*inv%5 for j,v in pd.items() if v*inv%5};prhs=prhs*inv%5
        piv.append(c);others=list(rids)
        for j in list(pd):
            s=col_rows[j];s.discard(pr)
            if s:heapq.heappush(heap,(len(s),-j if descending else j))
            else:del col_rows[j]
        for rid in others:
            if rid==pr:continue
            rd,rhs=rows[rid];factor=rd.get(c,0)
            if not factor:continue
            elim+=1;old=set(rd);oldn=len(rd)
            for j,v in pd.items():
                updates+=1;nv=(rd.get(j,0)-factor*v)%5
                if nv:rd[j]=nv
                else:rd.pop(j,None)
            rows[rid][1]=(rhs-factor*prhs)%5;new=set(rd);active+=len(new)-oldn
            for j in old-new:
                if j in col_rows:
                    s=col_rows[j];s.discard(rid)
                    if s:heapq.heappush(heap,(len(s),-j if descending else j))
                    else:del col_rows[j]
            for j in new-old:col_rows.setdefault(j,set()).add(rid);heapq.heappush(heap,(len(col_rows[j]),-j if descending else j))
            if not rd:
                if rows[rid][1]:contr.append([rid,rows[rid][1]])
                else:dep+=1
                del rows[rid]
        peak=max(peak,active)
        if contr:break
    for rid,(d,rhs) in rows.items():
        if d:raise AssertionError("nonzero residual row")
        if rhs:contr.append([rid,rhs])
        else:dep+=1
    assert len(piv)==695304 and dep==331470 and not contr
    return set(piv),{"rank":len(piv),"dependent_rows":dep,"contradictions":contr,"peak_active_nonzeros":peak,"row_eliminations":elim,"scalar_updates":updates}

def main():
    p=argparse.ArgumentParser();p.add_argument("--equations-zip",type=Path,required=True);p.add_argument("--columns-zip",type=Path,required=True);p.add_argument("--output-dir",type=Path,required=True);a=p.parse_args()
    eq,em=archive(a.equations_zip);cols,cm=archive(a.columns_zip)
    assert em["source_input_sha256"]==cm["source_input_sha256"] and cm["column_count"]==791676
    disp=[]
    with gzip.GzipFile(fileobj=io.BytesIO(cols)) as f:
        for i,line in enumerate(f):
            r=json.loads(line);assert r["column_id"]==i;disp.append(tuple(r["displacement"]))
    assert len(disp)==em["global_shared_columns"]
    a.output_dir.mkdir(parents=True,exist_ok=True);orders={}
    for desc,name in ((False,"ascending"),(True,"descending")):
        piv,stats=reduce(eq,em,desc);free=set(range(len(disp)))-piv
        bydisp={}
        for cid in free:
            k=f"{disp[cid][0]},{disp[cid][1]}";bydisp[k]=bydisp.get(k,0)+1
        path=a.output_dir/f"borromean_stage583ch_free_columns_{name}_f5.jsonl.gz"
        h=hashlib.sha256()
        with path.open("wb") as raw:
            with gzip.GzipFile(fileobj=raw,mode="wb",mtime=0) as gz:
                for cid in sorted(free):
                    line=(json.dumps({"column_id":cid,"displacement":disp[cid]},separators=(",",":"))+"\n").encode();gz.write(line);h.update(line)
        orders[name]={"rank":stats["rank"],"nullity":len(free),"free_columns_by_displacement":dict(sorted(bydisp.items())),
          "free_columns_jsonl_gzip":path.name,"free_columns_uncompressed_sha256":h.hexdigest(),
          "peak_active_nonzeros":stats["peak_active_nonzeros"],"row_eliminations":stats["row_eliminations"],"scalar_updates":stats["scalar_updates"]}
        del piv,free;gc.collect()
    assert all(x["nullity"]==96372 for x in orders.values())
    result={"stage":"583-CH-free-column-classification","field":"F5","source_input_sha256":em["source_input_sha256"],
      "columns_catalogue_sha256":cm["compressed_jsonl_sha256"],"equations_sha256":em["compressed_jsonl_sha256"],
      "global_columns":len(disp),"orders":orders,
      "interpretation":"Free-column sets are pivot-order dependent coordinate charts for the same 96,372-dimensional kernel; they are not canonical bases or invariant geometric subspaces.",
      "scope_limit":"Classifies free coordinates for two deterministic sparse elimination orders; does not construct a nullspace basis or establish nonlinear conjugacy."}
    (a.output_dir/"borromean_stage583ch_classificacao_colunas_livres_f5.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__":main()
