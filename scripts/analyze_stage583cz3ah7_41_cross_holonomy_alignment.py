#!/usr/bin/env python3
"""AH.7.41: cross-holonomy alignment of the 6x15 one-swap response matrices."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
import mpmath as mp

HASH37="64ad586ed138dfd49c31ecb2ed5323837f3f5a8fcb0c600fb2194e21e868663b"
HASH40="24393f3794d5a2d981004b296bbb2b62f7c7ed6b4fc5ecdc42df01daa046d726"
ZERO=mp.mpf("1e-70")
HOLONOMIES=("{1,4}","{2,3}")

def load_checked(path,digest,stage):
 raw=path.read_bytes();actual=hashlib.sha256(raw).hexdigest()
 if actual!=digest:raise ValueError(f"{stage} SHA-256 mismatch: {actual}")
 d=json.loads(raw)
 if d.get("status")!="validated" or d.get("stage")!=stage:raise ValueError(f"{stage} artifact invalid")
 return d

def pearson(x,y,precision=80):
 with mp.workdps(precision):
  if len(x)!=len(y) or len(x)<2:raise ValueError("invalid correlation vectors")
  mx=sum(x)/len(x);my=sum(y)/len(y)
  vx=sum((z-mx)**2 for z in x);vy=sum((z-my)**2 for z in y)
  if not vx or not vy:return None
  return (sum((a-mx)*(b-my) for a,b in zip(x,y))/mp.sqrt(vx*vy))

def rank_average(values):
 order=sorted(range(len(values)),key=lambda i:values[i]);ranks=[mp.mpf(0)]*len(values);i=0
 while i<len(order):
  j=i+1
  while j<len(order) and values[order[j]]==values[order[i]]:j+=1
  avg=mp.mpf((i+1)+j)/2
  for k in range(i,j):ranks[order[k]]=avg
  i=j
 return ranks

def proportionality(x,y,precision=80):
 with mp.workdps(precision):
  if len(x)!=len(y) or not x:raise ValueError("invalid proportionality vectors")
  denom=sum(a*a for a in x)
  if not denom:return {"scale":None,"relative_residual":None,"ratio_min":None,"ratio_max":None}
  alpha=sum(a*b for a,b in zip(x,y))/denom
  norm=sum(b*b for b in y)
  residual=mp.sqrt(sum((b-alpha*a)**2 for a,b in zip(x,y))/norm) if norm else mp.mpf(0)
  ratios=[b/a for a,b in zip(x,y) if abs(a)>ZERO]
  fmt=lambda z:mp.nstr(z,precision)
  return {"scale":fmt(alpha),"relative_residual":fmt(residual),
   "ratio_min":fmt(min(ratios)) if ratios else None,"ratio_max":fmt(max(ratios)) if ratios else None}

def decomp_vectors(data,kind):
 x=data[kind]
 rows=x["row_labels"];cols=x["column_labels"]
 rm=x["row_marginals"];cm=x["column_marginals"];inter=x["interaction_matrix"];grand=mp.mpf(x["grand_mean"])
 cells=[];interaction=[]
 for i,r in enumerate(rows):
  for j,c in enumerate(cols):
   interaction.append(mp.mpf(inter[i][j]))
   cells.append(grand+mp.mpf(rm[r]["effect"])+mp.mpf(cm[c]["effect"])+mp.mpf(inter[i][j]))
 return rows,cols,cells,interaction

def analyze(ah37,ah40,precision=80):
 if precision<50:raise ValueError("precision must be at least 50 digits")
 with mp.workdps(precision):
  vectors={};labels=None;source_rows={}
  for h in HOLONOMIES:
   v=ah40["results_by_holonomy"][h]
   rows,cols,signed,signed_inter=decomp_vectors(v["signed_I6_decomposition"],"")
   # decomp_vectors expects a wrapper, so use the actual object directly below.
   rows,cols,signed,signed_inter=decomp_vectors({"row_labels":v["row_labels"],"column_labels":v["column_labels"],**v["signed_I6_decomposition"]},"")
   _,_,absolute,abs_inter=decomp_vectors({"row_labels":v["row_labels"],"column_labels":v["column_labels"],**v["absolute_I6_decomposition"]},"")
   if labels is None:labels=(rows,cols)
   elif labels!=(rows,cols):raise ValueError("holonomy grids differ")
   source={(x["removed_from_center"],x["added_class"]):x for x in ah37["results_by_holonomy"][h]["neighbor_rows_ranked_by_fixed_witness_abs"]}
   if len(source)!=90:raise ValueError("AH.7.37 source matrix incomplete")
   for i,r in enumerate(rows):
    for j,c in enumerate(cols):
     src=source[(r,c)];k=i*len(cols)+j
     if abs(signed[k]-mp.mpf(src["fixed_witness_signed_I6_bits"]))>mp.mpf("1e-70"):
      raise ValueError(f"signed cell reconstruction mismatch {h}/{r}/{c}")
     if abs(absolute[k]-abs(signed[k]))>mp.mpf("1e-70"):
      raise ValueError(f"absolute cell reconstruction mismatch {h}/{r}/{c}")
   vectors[h]={"signed":signed,"absolute":absolute,"signed_interaction":signed_inter,"absolute_interaction":abs_inter,
    "row_effect_signed":[mp.mpf(v["signed_I6_decomposition"]["row_marginals"][r]["effect"]) for r in rows],
    "col_effect_signed":[mp.mpf(v["signed_I6_decomposition"]["column_marginals"][c]["effect"]) for c in cols],
    "row_effect_abs":[mp.mpf(v["absolute_I6_decomposition"]["row_marginals"][r]["effect"]) for r in rows],
    "col_effect_abs":[mp.mpf(v["absolute_I6_decomposition"]["column_marginals"][c]["effect"]) for c in cols]}
  a=vectors[HOLONOMIES[0]];b=vectors[HOLONOMIES[1]]
  def compare(x,y):
   nonzero=[(u,v) for u,v in zip(x,y) if abs(u)>ZERO and abs(v)>ZERO]
   zero_both=sum(abs(u)<=ZERO and abs(v)<=ZERO for u,v in zip(x,y))
   one_sided=sum((abs(u)<=ZERO) != (abs(v)<=ZERO) for u,v in zip(x,y))
   xx=[u for u,v in nonzero];yy=[v for u,v in nonzero]
   return {"total_cells":len(x),"nonzero_in_both":len(nonzero),"numerical_zero_in_both":zero_both,
    "zero_status_disagreement":one_sided,
    "pearson_r":mp.nstr(pearson(xx,yy,precision),precision) if len(xx)>1 else None,
    "spearman_rho":mp.nstr(pearson(rank_average(xx),rank_average(yy),precision),precision) if len(xx)>1 else None,
    "sign_concordance":sum((u>0)==(v>0) for u,v in nonzero),"sign_comparisons":len(nonzero),
    "proportionality":proportionality(xx,yy,precision)}
  comparisons={}
  for name in ("signed","absolute","signed_interaction","absolute_interaction","row_effect_signed","col_effect_signed","row_effect_abs","col_effect_abs"):
   comparisons[name]=compare(a[name],b[name])
  return {"status":"validated","stage":"AH.7.41","precision_decimal_digits":precision,
   "source_hashes":{"ah37":HASH37,"ah40":HASH40},
   "method":"Reconstruct all 90 cells from AH.7.40 two-way decompositions and reconcile to AH.7.37; compare cross-holonomy Pearson/Spearman, sign concordance and least-squares proportionality without intercept.",
   "numerical_zero_tolerance":"1e-70",
   "results":{"grid_dimensions":"6x15","comparisons":comparisons,
    "same_grid_labels":{"removed_classes":list(labels[0]),"inserted_classes":list(labels[1])}},
   "interpretation_limit":"Finite cross-holonomy alignment in the labelled one-swap neighborhood; no topological equivalence, causal, inferential, or universal claim."}

def main():
 p=argparse.ArgumentParser();p.add_argument("--ah37",type=Path,required=True);p.add_argument("--ah40",type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);p.add_argument("--precision",type=int,default=80);v=p.parse_args()
 d37=load_checked(v.ah37,HASH37,"AH.7.37");d40=load_checked(v.ah40,HASH40,"AH.7.40")
 d=analyze(d37,d40,v.precision);v.output.parent.mkdir(parents=True,exist_ok=True)
 v.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"comparisons":d["results"]["comparisons"]},sort_keys=True))
if __name__=="__main__":main()
