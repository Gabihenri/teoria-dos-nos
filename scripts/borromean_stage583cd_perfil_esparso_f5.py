#!/usr/bin/env python3
"""Exact sparsity profile of the audited Stage 583-CC matrix over F5."""
import argparse, collections, gzip, json, zipfile, io
from pathlib import Path

def member(path, suffix):
    with zipfile.ZipFile(path) as z:
        name=next(n for n in z.namelist() if n.endswith(suffix))
        return z.read(name)

def quantile(hist, q):
    n=sum(hist.values()); target=int(q*(n-1)); acc=0
    for value,count in sorted(hist.items()):
        if acc+count>target: return value
        acc+=count
    return 0

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--columns-zip",type=Path,required=True)
    p.add_argument("--equations-zip",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    cb=member(a.columns_zip,".jsonl.gz"); cc=member(a.equations_zip,".jsonl.gz")
    col_disp=[]
    with gzip.GzipFile(fileobj=io.BytesIO(cb)) as f:
        for line in f:
            r=json.loads(line); col_disp.append(tuple(r["displacement"]))
    degree=[0]*len(col_disp)
    byop={o:{"rows":0,"zero_coefficient_rows":0,"rhs_nonzero_rows":0,"nonzero_coefficients":0,"max_row_nonzeros":0,"row_nonzero_histogram":collections.Counter()} for o in ("x","y")}
    rhs_zero_coeff={"x":0,"y":0}
    with gzip.GzipFile(fileobj=io.BytesIO(cc)) as f:
        for line in f:
            r=json.loads(line); o=r["operator"]; s=byop[o]; n=len(r["coefficients"])
            s["rows"]+=1; s["zero_coefficient_rows"]+=n==0; s["rhs_nonzero_rows"]+=bool(r["rhs"]); s["nonzero_coefficients"]+=n; s["max_row_nonzeros"]=max(s["max_row_nonzeros"],n); s["row_nonzero_histogram"][str(n)]+=1
            rhs_zero_coeff[o]+=bool(r["rhs"]) and n==0
            for cid,v in r["coefficients"]: degree[cid]+=1
    isolated=collections.Counter(col_disp[i] for i,d in enumerate(degree) if d==0)
    hist=collections.Counter(degree)
    for o,s in byop.items():
        h=collections.Counter({int(k):v for k,v in s["row_nonzero_histogram"].items()})
        s["mean_row_nonzeros"]=round(s["nonzero_coefficients"]/s["rows"],6)
        s["median_row_nonzeros"]=quantile(h,.5); s["p90_row_nonzeros"]=quantile(h,.9); s["p99_row_nonzeros"]=quantile(h,.99)
        s["row_nonzero_histogram"]=dict(sorted((str(k),v) for k,v in h.items()))
    result={
      "stage":"583-CD-sparsity-profile","field":"F5","columns":len(col_disp),"rows":sum(s["rows"] for s in byop.values()),
      "operators":byop,"zero_coefficient_nonzero_rhs_rows":rhs_zero_coeff,
      "isolated_columns":sum(isolated.values()),"isolated_columns_by_displacement":{f"{x},{y}":n for (x,y),n in sorted(isolated.items())},
      "nonisolated_columns":sum(d>0 for d in degree),"column_degree_max":max(degree),"column_degree_mean":round(sum(degree)/len(degree),6),
      "column_degree_quantiles":{"p50":quantile(hist,.5),"p90":quantile(hist,.9),"p99":quantile(hist,.99),"p999":quantile(hist,.999)},
      "total_coefficient_nonzeros":sum(degree),
      "interpretation":"Descriptive sparsity profile only. Zero columns are unconstrained by this exported matrix; no rank or consistency conclusion is asserted."}
    a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__": main()
