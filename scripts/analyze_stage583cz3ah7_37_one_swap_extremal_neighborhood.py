#!/usr/bin/env python3
"""AH.7.37: one-swap neighborhood of the sixth-order extremal sextuple."""
from __future__ import annotations
import argparse, hashlib, importlib.util, itertools, json
from pathlib import Path
import mpmath as mp

HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah736",HERE/"analyze_stage583cz3ah7_36_extreme_sixth_order_provenance.py")
ah736=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah736)
base=ah736.base
EXPECTED_AH35="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"
EXPECTED_AH36="feb04a9748ea34769390e41bf0613d15870f96b09c799b831e02ea41f440f04e"
CENTER=("P04","P05","P11","P18","P20","P24")
WITNESS=("P13","11111111")

def load_checked(path,expected,stage):
 raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
 if digest!=expected: raise ValueError(f"{stage} SHA-256 mismatch: {digest}")
 data=json.loads(raw)
 if data.get("status")!="validated" or data.get("stage")!=stage: raise ValueError(f"{stage} artifact invalid")
 return data,digest

def one_swap_neighbors(center,universe,protected):
 center=set(center);outside=sorted(set(universe)-center-{protected})
 result=[]
 for removed in sorted(center):
  for added in outside:
   q=tuple(sorted((center-{removed})|{added}))
   result.append({"removed_from_center":removed,"added_class":added,"excluded_classes":list(q)})
 if len(result)!=90 or len({tuple(x["excluded_classes"]) for x in result})!=90:
  raise ValueError("one-swap neighborhood must contain exactly 90 distinct sextuples")
 for x in result:
  q=set(x["excluded_classes"])
  if protected in q or len(q^center)!=2: raise ValueError("invalid one-swap neighbor")
 return result

def analyze(inputs,ah35,ah36,precision=80):
 if precision<50: raise ValueError("precision must be at least 50 decimal digits")
 classes=base.ah727.ah718.prepare_classes(inputs[0],inputs[1],inputs[2],inputs[3])
 words=inputs[4].get("D8_class_order")
 if inputs[4].get("status")!="validated" or not isinstance(words,list) or len(words)!=30: raise ValueError("AH.7.20 input invalid")
 positive=sorted((c for c in classes if sum(map(sum,c["matrix"]))>0),key=lambda c:c["profile_id"])
 ids={c["profile_id"] for c in positive}
 if len(positive)!=22 or sum(c["multiplicity"] for c in positive)!=20909: raise ValueError("positive class partition mismatch")
 neighbors=one_swap_neighbors(CENTER,ids,WITNESS[0])
 qlist=[CENTER]+[tuple(x["excluded_classes"]) for x in neighbors]
 needed={tuple(sorted(E)) for Q in qlist for E in ah736.subsets_for(Q)}
 results={}
 for hi,h in enumerate(base.HOLONOMIES):
  cache={E:ah736.state_values(positive,words,hi,E,precision) for E in sorted(needed,key=lambda z:(len(z),z))}
  central_dec=ah736.decompose(CENTER,WITNESS,cache,precision)
  with mp.workdps(precision):
   central=mp.mpf(central_dec["signed_sum_bits"])
   prior=ah36["results_by_holonomy"][h]["dominant_sextuple_P13_11111111"]["signed_sum_bits"]
   if abs(central-mp.mpf(prior))>mp.mpf("1e-70"):
    raise ValueError(f"AH.7.36 central reconciliation failed for {h}")
   all_rows={tuple(x["excluded_classes"]):x for x in ah35["results_by_holonomy"][h]["all_sextuple_scenarios"]}
   center_summary=all_rows[CENTER]
   rows=[]
   for n in neighbors:
    Q=tuple(n["excluded_classes"])
    dec=ah736.decompose(Q,WITNESS,cache,precision)
    signed=mp.mpf(dec["signed_sum_bits"])
    global_row=all_rows[Q]
    rows.append({**n,
     "fixed_witness_signed_I6_bits":dec["signed_sum_bits"],
     "fixed_witness_abs_I6_bits":mp.nstr(abs(signed),precision),
     "delta_from_center_bits":mp.nstr(signed-central,precision),
     "by_exclusion_order_signed_bits":dec["by_exclusion_order_signed_bits"],
     "positive_term_sum_bits":dec["positive_term_sum_bits"],
     "negative_term_sum_bits":dec["negative_term_sum_bits"],
     "cancellation_ratio":dec["cancellation_ratio"],
     "global_max_abs_I6_bits":global_row["max_abs_sixth_order_bits"],
     "global_max_witness":global_row["max_interaction_cell"],
     "fixed_witness_is_global_max_witness":global_row["max_interaction_cell"]["retained_class"]==WITNESS[0] and global_row["max_interaction_cell"]["word"]==WITNESS[1],
     "crossing_events":global_row["crossing_events"]})
   rows.sort(key=lambda x:(-mp.mpf(x["fixed_witness_abs_I6_bits"]),x["excluded_classes"]))
   abs_values=[mp.mpf(x["fixed_witness_abs_I6_bits"]) for x in rows]
   center_abs=abs(central)
   rank=1+sum(v>center_abs for v in abs_values)
   by_removed={}
   for pid in sorted(set(x["removed_from_center"] for x in rows)):
    z=[mp.mpf(x["fixed_witness_abs_I6_bits"]) for x in rows if x["removed_from_center"]==pid]
    by_removed[pid]={"neighbor_count":len(z),"mean_abs_I6_bits":mp.nstr(sum(z)/len(z),precision),
     "max_abs_I6_bits":mp.nstr(max(z),precision),"min_abs_I6_bits":mp.nstr(min(z),precision)}
   by_added={}
   for pid in sorted(set(x["added_class"] for x in rows)):
    z=[mp.mpf(x["fixed_witness_abs_I6_bits"]) for x in rows if x["added_class"]==pid]
    by_added[pid]={"neighbor_count":len(z),"mean_abs_I6_bits":mp.nstr(sum(z)/len(z),precision),
     "max_abs_I6_bits":mp.nstr(max(z),precision),"min_abs_I6_bits":mp.nstr(min(z),precision)}
   top3=rows[:3];bottom3=rows[-3:]
   results[h]={"center":{"excluded_classes":list(CENTER),"witness":{"retained_class":WITNESS[0],"word":WITNESS[1]},
      "signed_I6_bits":mp.nstr(central,precision),"global_max_abs_I6_bits":center_summary["max_abs_sixth_order_bits"],
      "rank_by_abs_fixed_witness_among_center_and_90_neighbors":rank,
      "neighbors_with_larger_abs_fixed_witness":sum(v>center_abs for v in abs_values),
      "neighbors_with_smaller_abs_fixed_witness":sum(v<center_abs for v in abs_values)},
    "neighbor_count":len(rows),"neighbor_rows_ranked_by_fixed_witness_abs":rows,
    "strongest_three_decompositions":[{k:v for k,v in x.items() if k in ("removed_from_center","added_class","excluded_classes","fixed_witness_signed_I6_bits","by_exclusion_order_signed_bits","cancellation_ratio")} for x in top3],
    "weakest_three_decompositions":[{k:v for k,v in x.items() if k in ("removed_from_center","added_class","excluded_classes","fixed_witness_signed_I6_bits","by_exclusion_order_signed_bits","cancellation_ratio")} for x in bottom3],
    "grouped_by_removed_class":by_removed,"grouped_by_added_class":by_added,
    "neighbors_where_fixed_witness_is_also_global_max_witness":sum(x["fixed_witness_is_global_max_witness"] for x in rows),
    "precision_decimal_digits":precision}
 return {"status":"validated","stage":"AH.7.37","center_sextuple":list(CENTER),"fixed_witness":{"retained_class":WITNESS[0],"word":WITNESS[1]},
  "neighbor_definition":"All one-class replacements of the center sextuple, excluding replacements that would delete the protected witness P13. Exactly 6*15=90 distinct neighbors per holonomy.",
  "method":"Recompute all subset marginals for the center and 90 neighbors from source census integers. Recompute fixed-witness I6 with arbitrary precision; compare each neighbor's global maximum and crossing count against the homologated AH.7.35 exhaustive census. Reconcile center I6 against AH.7.36 within 1e-70.",
  "precision":"80-decimal-digit arbitrary precision from decimal integer counts; accumulation remains inside the requested precision context.",
  "source_hashes":{"ah35":EXPECTED_AH35,"ah36":EXPECTED_AH36},
  "interpretation_limit":"Finite local landscape in the labelled 22-class deletion space, not an isotopy invariant, causal result, inferential statistic, or global optimum outside the previously censused finite universe.",
  "results_by_holonomy":results}

def main():
 p=argparse.ArgumentParser()
 for n in ("ah71","ab","ah716","ah717","ah720"):p.add_argument("--"+n,type=Path,required=True)
 p.add_argument("--ah35",type=Path,required=True);p.add_argument("--ah36",type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);p.add_argument("--precision",type=int,default=80);v=p.parse_args()
 d35,_=load_checked(v.ah35,EXPECTED_AH35,"AH.7.35")
 d36,_=load_checked(v.ah36,EXPECTED_AH36,"AH.7.36")
 src=[base.load_json(getattr(v,n),n) for n in ("ah71","ab","ah716","ah717","ah720")]
 d=analyze(src,d35,d36,v.precision)
 v.output.parent.mkdir(parents=True,exist_ok=True);v.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"neighbors":{h:d["results_by_holonomy"][h]["neighbor_count"] for h in base.HOLONOMIES},
  "center_rank":{h:d["results_by_holonomy"][h]["center"]["rank_by_abs_fixed_witness_among_center_and_90_neighbors"] for h in base.HOLONOMIES}},sort_keys=True))
if __name__=="__main__":main()
