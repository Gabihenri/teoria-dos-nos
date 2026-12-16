#!/usr/bin/env python3
"""Stage 583-CJ: third, hash-prioritized deterministic sparse pivot order."""
import argparse,gzip,hashlib,heapq,io,json,zipfile,gc
from pathlib import Path

def load(path):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            data=z.read(next(n for n in z.namelist() if n.endswith(".jsonl.gz")))
            m=json.loads(z.read(next(n for n in z.namelist() if n.endswith(".manifest.json"))))
    else:
        data=path.read_bytes();m=json.loads(path.with_name(path.name.replace(".jsonl.gz",".manifest.json")).read_text())
    assert hashlib.sha256(data).hexdigest()==m["compressed_jsonl_sha256"]
    return data,m

def priority(x):
    return int.from_bytes(hashlib.sha256(f"stage583cj:{x}".encode()).digest()[:8],"big")

def reduce(data,m):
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
    heap=[(len(s),priority(c),c) for c,s in col_rows.items()];heapq.heapify(heap)
    piv=[];dep=elim=updates=0;contr=[];active=nnz;peak=active
    while heap:
        while heap:
            deg,_,c=heapq.heappop(heap)
            if c in col_rows and len(col_rows[c])==deg and deg:break
        else:break
        rids=col_rows[c];pr=min(rids,key=lambda r:(len(rows[r][0]),priority(r)))
        pd,prhs=rows.pop(pr);active-=len(pd);inv=pow(pd[c],-1,5)
        if inv!=1:pd={j:v*inv%5 for j,v in pd.items() if v*inv%5};prhs=prhs*inv%5
        piv.append(c);others=list(rids)
        for j in list(pd):
            s=col_rows[j];s.discard(pr)
            if s:heapq.heappush(heap,(len(s),priority(j),j))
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
                    if s:heapq.heappush(heap,(len(s),priority(j),j))
                    else:del col_rows[j]
            for j in new-old:col_rows.setdefault(j,set()).add(rid);heapq.heappush(heap,(len(col_rows[j]),priority(j),j))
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
    p=argparse.ArgumentParser();p.add_argument("--equations",type=Path,required=True);p.add_argument("--columns",type=Path,required=True);p.add_argument("--output-dir",type=Path,required=True);a=p.parse_args()
    eq,em=load(a.equations);cols,cm=load(a.columns)
    assert em["source_input_sha256"]==cm["source_input_sha256"] and cm["column_count"]==791676
    disp=[]
    with gzip.GzipFile(fileobj=io.BytesIO(cols)) as f:
        for i,line in enumerate(f):
            r=json.loads(line);assert r["column_id"]==i;disp.append(tuple(r["displacement"]))
    piv,stats=reduce(eq,em);free=set(range(len(disp)))-piv
    assert len(free)==96372
    bydisp={}
    for cid in free:
        k=f"{disp[cid][0]},{disp[cid][1]}";bydisp[k]=bydisp.get(k,0)+1
    a.output_dir.mkdir(parents=True,exist_ok=True);out=a.output_dir/"borromean_stage583cj_free_columns_hash_f5.jsonl.gz";h=hashlib.sha256()
    with out.open("wb") as raw:
        with gzip.GzipFile(fileobj=raw,mode="wb",mtime=0) as gz:
            for cid in sorted(free):
                line=(json.dumps({"column_id":cid,"displacement":disp[cid]},sort_keys=True,separators=(",",":"))+"\n").encode();gz.write(line);h.update(line)
    cert={"stage":"583-CJ-hash-pivot-free-coordinate-classification","field":"F5","source_input_sha256":em["source_input_sha256"],
      "equations_sha256":em["compressed_jsonl_sha256"],"columns_catalogue_sha256":cm["compressed_jsonl_sha256"],
      "global_columns":len(disp),"rank":stats["rank"],"nullity":len(free),"dependent_rows":stats["dependent_rows"],
      "contradictions":stats["contradictions"],"free_columns_by_displacement":dict(sorted(bydisp.items())),
      "free_columns_file":out.name,"free_columns_uncompressed_sha256":h.hexdigest(),
      "peak_active_nonzeros":stats["peak_active_nonzeros"],"row_eliminations":stats["row_eliminations"],"scalar_updates":stats["scalar_updates"],
      "pivot_rule":"minimum active column degree; SHA-256 priority of stage583cj:<column_id> for column ties; minimum active row weight and SHA-256 priority of stage583cj:<row_id> for row ties.",
      "scope_limit":"Third deterministic sparse pivot heuristic; classifies one coordinate chart only, does not construct a canonical kernel basis or establish nonlinear conjugacy."}
    (a.output_dir/"borromean_stage583cj_classificacao_pivoteamento_hash_f5.json").write_text(json.dumps(cert,indent=2,sort_keys=True)+"\n")
    print(json.dumps(cert,sort_keys=True))
if __name__=="__main__":main()
