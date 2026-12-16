#!/usr/bin/env python3
"""AH.7.40: balanced two-way decomposition of the 6x15 one-swap neighborhood."""
from __future__ import annotations
import argparse,hashlib,importlib.util,json
from pathlib import Path
import mpmath as mp

EXPECTED_AH37="64ad586ed138dfd49c31ecb2ed5323837f3f5a8fcb0c600fb2194e21e868663b"
REMOVED=("P04","P05","P11","P18","P20","P24")
ZERO_TOL=mp.mpf("1e-70")

def load_checked(path):
 raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
 if digest!=EXPECTED_AH37:raise ValueError(f"AH.7.37 SHA-256 mismatch: {digest}")
 d=json.loads(raw)
 if d.get("status")!="validated" or d.get("stage")!="AH.7.37":raise ValueError("AH.7.37 artifact invalid")
 return d

def two_way(values,row_labels,col_labels,precision=80):
 with mp.workdps(precision):
  nr=len(row_labels);nc=len(col_labels)
  if nr!=6 or nc!=15 or len(values)!=nr or any(len(x)!=nc for x in values):
   raise ValueError("expected complete balanced 6x15 matrix")
  grand=sum(sum(row) for row in values)/(nr*nc)
  row_means=[sum(row)/nc for row in values]
  col_means=[sum(values[i][j] for i in range(nr))/nr for j in range(nc)]
  row_effects=[x-grand for x in row_means]
  col_effects=[x-grand for x in col_means]
  interaction=[[values[i][j]-grand-row_effects[i]-col_effects[j] for j in range(nc)] for i in range(nr)]
  ss_total=sum((values[i][j]-grand)**2 for i in range(nr) for j in range(nc))
  ss_row=nc*sum(x*x for x in row_effects)
  ss_col=nr*sum(x*x for x in col_effects)
  ss_interaction=sum(x*x for row in interaction for x in row)
  discrepancy=ss_total-(ss_row+ss_col+ss_interaction)
  if abs(discrepancy)>mp.mpf("1e-65")*max(mp.mpf(1),ss_total):
   raise ValueError(f"sum-of-squares identity failed: {discrepancy}")
  fmt=lambda x:mp.nstr(x,precision)
  ranked=[]
  for i,r in enumerate(row_labels):
   for j,c in enumerate(col_labels):
    ranked.append({"removed_class":r,"added_class":c,"cell_value":fmt(values[i][j]),
     "interaction_residual":fmt(interaction[i][j])})
  ranked_pos=sorted(ranked,key=lambda x:mp.mpf(x["interaction_residual"]),reverse=True)
  ranked_neg=sorted(ranked,key=lambda x:mp.mpf(x["interaction_residual"]))
  return {"grand_mean":fmt(grand),
   "row_marginals":{r:{"mean":fmt(row_means[i]),"effect":fmt(row_effects[i])} for i,r in enumerate(row_labels)},
   "column_marginals":{c:{"mean":fmt(col_means[j]),"effect":fmt(col_effects[j])} for j,c in enumerate(col_labels)},
   "interaction_matrix":[[fmt(x) for x in row] for row in interaction],
   "sum_squares":{"total":fmt(ss_total),"removed_class":fmt(ss_row),"inserted_class":fmt(ss_col),
    "pair_interaction":fmt(ss_interaction),"identity_discrepancy":fmt(discrepancy),
    "share_removed_class":fmt(ss_row/ss_total if ss_total else 0),
    "share_inserted_class":fmt(ss_col/ss_total if ss_total else 0),
    "share_pair_interaction":fmt(ss_interaction/ss_total if ss_total else 0)},
   "largest_positive_interactions":ranked_pos[:10],"largest_negative_interactions":ranked_neg[:10]}

def analyze(ah37,precision=80):
 if precision<50:raise ValueError("precision must be at least 50 digits")
 results={}
 for h,v in ah37["results_by_holonomy"].items():
  records=v["neighbor_rows_ranked_by_fixed_witness_abs"]
  row_labels=sorted(REMOVED);col_labels=sorted({x["added_class"] for x in records})
  if len(records)!=90 or len(col_labels)!=15:raise ValueError("AH.7.37 grid dimensions invalid")
  grid={(x["removed_from_center"],x["added_class"]):x for x in records}
  if len(grid)!=90 or set(r for r,c in grid)!=set(row_labels) or set(c for r,c in grid)!=set(col_labels):
   raise ValueError("missing or duplicate factorial cell")
  with mp.workdps(precision):
   signed=[[mp.mpf(grid[(r,c)]["fixed_witness_signed_I6_bits"]) for c in col_labels] for r in row_labels]
   absolute=[[abs(x) for x in row] for row in signed]
   signed_dec=two_way(signed,row_labels,col_labels,precision)
   abs_dec=two_way(absolute,row_labels,col_labels,precision)
   p25=[absolute[i][col_labels.index("P25")] for i in range(6)]
   p17=[absolute[i][col_labels.index("P17")] for i in range(6)]
   fmt=lambda x:mp.nstr(x,precision)
   def profile(vals):
    z=sorted(vals)
    return {"mean":fmt(sum(vals)/len(vals)),"min":fmt(z[0]),"max":fmt(z[-1]),
     "range":fmt(z[-1]-z[0]),"max_min_ratio":fmt(z[-1]/z[0] if z[0] else mp.inf)}
   results[h]={"row_labels":list(row_labels),"column_labels":list(col_labels),
    "signed_I6_decomposition":signed_dec,"absolute_I6_decomposition":abs_dec,
    "P25_insertion_abs_effect_across_six_removals":profile(p25),
    "P17_insertion_abs_effect_across_six_removals":profile(p17),
    "P25_abs_effect_by_removed_class":{r:fmt(p25[i]) for i,r in enumerate(row_labels)},
    "P17_abs_effect_by_removed_class":{r:fmt(p17[i]) for i,r in enumerate(row_labels)},
    "numerically_zero_cells_abs_I6_below_1e-70":sum(x<ZERO_TOL for row in absolute for x in row)}
 return {"status":"validated","stage":"AH.7.40","precision_decimal_digits":precision,
  "design":{"rows_removed_classes":6,"columns_inserted_classes":15,"cells_per_holonomy":90,
   "balanced_complete":True,"response_variables":["signed I6(P13;11111111)","absolute value of I6(P13;11111111)"]},
  "method":"Balanced two-way additive decomposition into grand mean, removed-class main effect, inserted-class main effect, and pair interaction residual. Sum-of-squares identity is checked at 80-digit precision. This is descriptive, not inferential ANOVA.",
  "source_sha256":EXPECTED_AH37,"zero_tolerance_bits":"1e-70",
  "interpretation_limit":"Finite factorial decomposition of this labelled one-swap neighborhood; not inferential ANOVA, causality, isotopy invariance, or universality.",
  "results_by_holonomy":results}

def main():
 p=argparse.ArgumentParser();p.add_argument("--ah37",type=Path,required=True);p.add_argument("--output",type=Path,required=True)
 p.add_argument("--precision",type=int,default=80);v=p.parse_args()
 ah37=load_checked(v.ah37);d=analyze(ah37,v.precision)
 v.output.parent.mkdir(parents=True,exist_ok=True);v.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"variance_shares":{h:d["results_by_holonomy"][h]["absolute_I6_decomposition"]["sum_squares"] for h in d["results_by_holonomy"]}},sort_keys=True))
if __name__=="__main__":main()
