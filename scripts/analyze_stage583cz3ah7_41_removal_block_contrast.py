#!/usr/bin/env python3
"""AH.7.41: contrast two removal-class blocks across all inserted classes."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
import mpmath as mp

EXPECTED_AH37="64ad586ed138dfd49c31ecb2ed5323837f3f5a8fcb0c600fb2194e21e868663b"
BLOCK_A=("P04","P20","P24")
BLOCK_B=("P05","P11","P18")
ZERO=mp.mpf("1e-70")

def load_checked(path):
 raw=path.read_bytes()
 if hashlib.sha256(raw).hexdigest()!=EXPECTED_AH37:raise ValueError("AH.7.37 checksum mismatch")
 d=json.loads(raw)
 if d.get("status")!="validated" or d.get("stage")!="AH.7.37":raise ValueError("invalid AH.7.37 source")
 return d

def block_decomposition(matrix,precision=80):
 with mp.workdps(precision):
  # matrix rows are A and B; 15 columns each
  if len(matrix)!=2 or any(len(r)!=15 for r in matrix):raise ValueError("expected 2x15 matrix")
  gm=sum(sum(r) for r in matrix)/30
  rm=[sum(r)/15 for r in matrix]
  cm=[(matrix[0][j]+matrix[1][j])/2 for j in range(15)]
  re=[x-gm for x in rm];ce=[x-gm for x in cm]
  residual=[[matrix[i][j]-gm-re[i]-ce[j] for j in range(15)] for i in range(2)]
  ss0=sum((matrix[i][j]-gm)**2 for i in range(2) for j in range(15))
  ssr=15*sum(x*x for x in re);ssc=2*sum(x*x for x in ce)
  ssi=sum(x*x for row in residual for x in row)
  err=ss0-ssr-ssc-ssi
  if abs(err)>mp.mpf("1e-65")*max(mp.mpf(1),ss0):raise ValueError("2x15 SS identity failed")
  fmt=lambda x:mp.nstr(x,precision)
  return {"grand_mean":fmt(gm),"block_means":{"A":fmt(rm[0]),"B":fmt(rm[1])},
   "block_effects":{"A":fmt(re[0]),"B":fmt(re[1])},
   "sum_squares":{"total":fmt(ss0),"block":fmt(ssr),"inserted_class":fmt(ssc),"block_by_inserted_interaction":fmt(ssi),
    "share_block":fmt(ssr/ss0 if ss0 else 0),"share_inserted_class":fmt(ssc/ss0 if ss0 else 0),
    "share_block_by_inserted_interaction":fmt(ssi/ss0 if ss0 else 0),"identity_discrepancy":fmt(err)}}

def analyze(d,precision=80):
 if precision<50:raise ValueError("precision must be >= 50")
 output={}
 for h,v in d["results_by_holonomy"].items():
  rec=v["neighbor_rows_ranked_by_fixed_witness_abs"]
  grid={(x["removed_from_center"],x["added_class"]):x for x in rec}
  cols=sorted({x["added_class"] for x in rec})
  if len(rec)!=90 or len(grid)!=90 or len(cols)!=15:raise ValueError("incomplete or duplicate 6x15 grid")
  if {x["removed_from_center"] for x in rec}!=set(BLOCK_A+BLOCK_B):raise ValueError("unexpected removed-class labels")
  with mp.workdps(precision):
   bycol=[]
   for c in cols:
    vals={}
    for b,rows in (("A",BLOCK_A),("B",BLOCK_B)):
     cell=[grid[(r,c)] for r in rows]
     signed=[mp.mpf(x["fixed_witness_signed_I6_bits"]) for x in cell]
     absolute=[abs(x) for x in signed]
     vals[b]={"signed_mean":sum(signed)/3,"absolute_mean":sum(absolute)/3}
    da=vals["A"]["absolute_mean"];db=vals["B"]["absolute_mean"]
    ds=vals["A"]["signed_mean"]-vals["B"]["signed_mean"]
    bycol.append({"added_class":c,"A_mean_abs_I6":mp.nstr(da,precision),"B_mean_abs_I6":mp.nstr(db,precision),
     "contrast_abs_A_minus_B":mp.nstr(da-db,precision),
     "absolute_mean_ratio_A_over_B":None if db==0 else mp.nstr(da/db,precision),
     "A_mean_signed_I6":mp.nstr(vals["A"]["signed_mean"],precision),
     "B_mean_signed_I6":mp.nstr(vals["B"]["signed_mean"],precision),
     "contrast_signed_A_minus_B":mp.nstr(ds,precision)})
   abs_matrix=[[mp.mpf(x["A_mean_abs_I6"]) for x in bycol],[mp.mpf(x["B_mean_abs_I6"]) for x in bycol]]
   signed_matrix=[[mp.mpf(x["A_mean_signed_I6"]) for x in bycol],[mp.mpf(x["B_mean_signed_I6"]) for x in bycol]]
   for x in bycol:
    x["contrast_sign_abs"]="positive" if mp.mpf(x["contrast_abs_A_minus_B"])>ZERO else "negative" if mp.mpf(x["contrast_abs_A_minus_B"])<-ZERO else "numerically_zero"
    x["contrast_sign_signed"]="positive" if mp.mpf(x["contrast_signed_A_minus_B"])>ZERO else "negative" if mp.mpf(x["contrast_signed_A_minus_B"])<-ZERO else "numerically_zero"
   output[h]={"block_A":list(BLOCK_A),"block_B":list(BLOCK_B),"class_contrasts":bycol,
    "largest_positive_abs_contrasts":sorted(bycol,key=lambda x:mp.mpf(x["contrast_abs_A_minus_B"]),reverse=True)[:5],
    "largest_negative_abs_contrasts":sorted(bycol,key=lambda x:mp.mpf(x["contrast_abs_A_minus_B"]))[:5],
    "absolute_value_decomposition":block_decomposition(abs_matrix,precision),
    "signed_value_decomposition":block_decomposition(signed_matrix,precision),
    "count_positive_abs_contrasts":sum(x["contrast_sign_abs"]=="positive" for x in bycol),
    "count_negative_abs_contrasts":sum(x["contrast_sign_abs"]=="negative" for x in bycol),
    "count_numerically_zero_abs_contrasts":sum(x["contrast_sign_abs"]=="numerically_zero" for x in bycol)}
 return {"status":"validated","stage":"AH.7.41","precision_decimal_digits":precision,
  "source_sha256":EXPECTED_AH37,"block_definition":{"A":list(BLOCK_A),"B":list(BLOCK_B)},
  "method":"Per inserted class, compare means across the three removals in block A and the three in block B. Decompose the reduced balanced 2x15 matrix into block, inserted-class and block-by-inserted-class components, separately for signed I6 and |I6|.",
  "interpretation_limit":"Exploratory contrast on a partition selected from AH.7.40; not independent confirmation, inferential statistics, causality or a topological invariant.",
  "results_by_holonomy":output}

def main():
 p=argparse.ArgumentParser();p.add_argument("--ah37",type=Path,required=True);p.add_argument("--output",type=Path,required=True);p.add_argument("--precision",type=int,default=80);a=p.parse_args()
 d=analyze(load_checked(a.ah37),a.precision);a.output.parent.mkdir(parents=True,exist_ok=True)
 a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"counts":{h:{k:d["results_by_holonomy"][h][k] for k in ("count_positive_abs_contrasts","count_negative_abs_contrasts","count_numerically_zero_abs_contrasts")} for h in d["results_by_holonomy"]}},sort_keys=True))
if __name__=="__main__":main()
