#!/usr/bin/env python3
"""AH.7.34: exhaustive fifth-order class-deletion interaction census."""
from __future__ import annotations
import argparse, importlib.util, itertools, json, math
from pathlib import Path
HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah728",HERE/"analyze_stage583cz3ah7_28_leave_one_class_out.py")
a=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(a)

def fifth_order_from_subset_map(subset_values,quintuple):
 q=tuple(quintuple)
 if len(q)!=5:raise ValueError("exactly five deleted classes required")
 total=0.0
 for k in range(6):
  for sub in itertools.combinations(q,k):
   value=subset_values.get(tuple(sorted(sub)))
   if value is None or not math.isfinite(value):raise ValueError("all 32 subset states must be finite")
   total+=((-1)**(5-k))*value
 return total

def analyze(ah71,ab,ah716,ah717,ah720):
 if ah720.get("status")!="validated":raise ValueError("AH.7.20 invalid")
 classes=a.ah727.ah718.prepare_classes(ah71,ab,ah716,ah717)
 words=ah720.get("D8_class_order")
 if not isinstance(words,list) or len(words)!=30 or a.TARGET not in words:raise ValueError("D8 word order invalid")
 positive=sorted((c for c in classes if sum(map(sum,c["matrix"]))>0),key=lambda c:c["profile_id"])
 if len(positive)!=22 or sum(c["multiplicity"] for c in positive)!=20909:raise ValueError("positive class partition mismatch")
 ids=[c["profile_id"] for c in positive];byid={c["profile_id"]:c for c in positive}
 if len(set(ids))!=22:raise ValueError("duplicate profile IDs")
 results={}
 for hi,h in enumerate(a.HOLONOMIES):
  cache={};state_info={}
  exclusion_sets=[()]
  for k in (1,2,3,4,5):exclusion_sets.extend(itertools.combinations(ids,k))
  for excluded in exclusion_sets:
   ex=set(excluded);selected=[c for c in positive if c["profile_id"] not in ex]
   N=sum(c["multiplicity"]*sum(row[hi] for row in c["matrix"]) for c in selected)
   nw=[sum(c["multiplicity"]*c["matrix"][wi][hi] for c in selected) for wi in range(len(words))]
   logs={};near=near_weighted=0
   for c in selected:
    cm=sum(row[hi] for row in c["matrix"])
    for wi,w in enumerate(words):
     n=c["matrix"][wi][hi];wm=nw[wi]
     if n>0 and N>0 and wm>0 and cm>0:
      lr=math.log2(n*N/(wm*cm));key=(c["profile_id"],w);logs[key]=lr
      if abs(lr)<=a.THRESHOLD:near+=1;near_weighted+=c["multiplicity"]
   cache[tuple(excluded)]=logs
   state_info[tuple(excluded)]={"remaining_class_count":len(selected),
    "remaining_component_count":sum(c["multiplicity"] for c in selected),
    "total_mass":N,"near_pairs":near,"near_weighted":near_weighted}
  base=cache[()]
  target={}
  for q in ("P04","P20","P24","P11","P18","P05","P25"):
   if q not in byid:continue
   others=[x for x in ids if x!=q];vals=[]
   for triple in itertools.combinations(others,4):
    logs=cache[tuple(sorted(triple))];key=(q,a.TARGET)
    if key in logs:vals.append(abs(logs[key]))
   target[q]={"scenarios":len(vals),"expected_scenarios":math.comb(21,4),
    "near_scenarios":sum(x<=a.THRESHOLD for x in vals),
    "outside_scenarios":sum(x>a.THRESHOLD for x in vals),
    "min_distance_bits":min(vals) if vals else None,"max_distance_bits":max(vals) if vals else None,
    "all_scenarios_near":len(vals)==math.comb(21,4) and all(x<=a.THRESHOLD for x in vals)}
  quints=[];all_abs=[];entered=exited=entered_weighted=exited_weighted=0;near_pair_exposure=near_component_exposure=0
  for quint in itertools.combinations(ids,5):
   full=cache[quint];max_abs=0.;witness=None;sum_abs=0.;count=0;ent=out=entw=outw=0;near=nearw=0
   for key,l5 in full.items():
    if key not in base:continue
    subvals={}
    valid=True
    for k in range(6):
     for sub in itertools.combinations(quint,k):
      value=cache[tuple(sorted(sub))].get(key)
      if value is None:valid=False;break
      subvals[tuple(sorted(sub))]=value
     if not valid:break
    if not valid:continue
    subvals[quint]=l5
    i5=fifth_order_from_subset_map(subvals,quint);ai=abs(i5)
    count+=1;sum_abs+=ai;all_abs.append(ai)
    if ai>max_abs:
     max_abs=ai;witness={"retained_class":key[0],"word":key[1],"signed_fifth_order_bits":i5}
    was=abs(base[key])<=a.THRESHOLD;now=abs(l5)<=a.THRESHOLD
    if now:near+=1;nearw+=byid[key[0]]["multiplicity"]
    if was!=now:
     if now:ent+=1;entered+=1;entw+=byid[key[0]]["multiplicity"];entered_weighted+=byid[key[0]]["multiplicity"]
     else:out+=1;exited+=1;outw+=byid[key[0]]["multiplicity"];exited_weighted+=byid[key[0]]["multiplicity"]
   near_pair_exposure+=near;near_component_exposure+=nearw
   quints.append({"excluded_classes":list(quint),"remaining_class_count":17,
    "remaining_component_count":state_info[quint]["remaining_component_count"],
    "near_class_word_pairs":near,"near_component_cells":nearw,
    "entered_pairs":ent,"exited_pairs":out,"crossing_events":ent+out,"entered_component_weight":entw,"exited_component_weight":outw,
    "evaluated_fifth_order_cells":count,"max_abs_fifth_order_bits":max_abs,
    "max_interaction_cell":witness,"sum_abs_fifth_order_bits":sum_abs,
    "mean_abs_fifth_order_bits":sum_abs/count if count else 0.0})
  ranked=sorted(quints,key=lambda x:(-x["max_abs_fifth_order_bits"],-x["crossing_events"],x["excluded_classes"]))
  rankcross=sorted(quints,key=lambda x:(-x["crossing_events"],-x["max_abs_fifth_order_bits"],x["excluded_classes"]))
  ordered=sorted(all_abs)
  results[h]={"baseline":{"total_mass":state_info[()]["total_mass"],
    "near_class_word_pairs":state_info[()]["near_pairs"],"near_component_cells":state_info[()]["near_weighted"]},
   "summary":{"class_quintuple_exclusions":len(quints),"expected_quintuples":math.comb(22,5),
    "evaluated_fifth_order_cells":len(all_abs),"crossing_events":entered+exited,
    "entered_pairs":entered,"exited_pairs":exited,"entered_component_weight":entered_weighted,"exited_component_weight":exited_weighted,
    "near_pair_exposure_across_quintuples":near_pair_exposure,"near_component_exposure_across_quintuples":near_component_exposure,
    "quintuples_with_any_crossing":sum(x["crossing_events"]>0 for x in quints),
    "quintuples_with_max_residual_gt_0_01_bits":sum(x["max_abs_fifth_order_bits"]>0.01 for x in quints),
    "quintuples_with_max_residual_gt_0_1_bits":sum(x["max_abs_fifth_order_bits"]>0.1 for x in quints),
    "median_abs_fifth_order_bits":ordered[len(ordered)//2] if ordered else 0.,
    "max_abs_fifth_order_bits":ranked[0]["max_abs_fifth_order_bits"],
    "max_fifth_order_quintuple":ranked[0]["excluded_classes"],
    "max_crossing_quintuple":rankcross[0]["excluded_classes"]},
   "largest_fifth_order_quintuples":ranked[:25],"largest_crossing_quintuples":rankcross[:25],
   "target_word_class_robustness":target,"all_quintuple_scenarios":quints}
 return {"status":"validated","stage":"AH.7.34","target_word":a.TARGET,"threshold_bits":a.THRESHOLD,
  "source_hashes":a.EXPECTED,
  "fifth_order_definition":"I5(Q;c,w)=sum over E subset Q of (-1)^(5-|E|) f(E), where Q has five deleted classes and f(E)=log2 R after excluding E.",
  "method":"Exhaust all C(22,5)=26,334 unordered quintuple exclusions per holonomy. Cache all exclusion states of orders zero through five and evaluate the fifth finite difference over all 32 subset states for each retained positive class-word cell defined in every state. Boundary crossings compare the quintuple-exclusion state with baseline.",
  "interpretation_limit":"Finite deterministic fifth-order non-additivity in the marginal-recomputed log2 R functional; not causal interaction, inferential significance, isotopy invariance, or universality.",
  "results_by_holonomy":results}
def main():
 p=argparse.ArgumentParser()
 for n in ("ah71","ab","ah716","ah717","ah720"):p.add_argument("--"+n,type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);v=p.parse_args()
 d=analyze(*(a.load_json(getattr(v,n),n) for n in ("ah71","ab","ah716","ah717","ah720")))
 v.output.parent.mkdir(parents=True,exist_ok=True);v.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({h:d["results_by_holonomy"][h]["summary"] for h in a.HOLONOMIES},sort_keys=True))
if __name__=="__main__":main()

# Exhaustive domain: C(22,5)=26,334 unordered quintuples per holonomy.

# Include both deduplicated and multiplicity-weighted exposure summaries.

# Fifth-order finite difference uses all 32 subset states per quintuple.
