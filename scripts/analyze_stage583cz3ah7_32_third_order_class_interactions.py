#!/usr/bin/env python3
"""AH.7.32: exhaustive third-order class-deletion interaction census."""
from __future__ import annotations
import argparse, importlib.util, itertools, json, math
from pathlib import Path
HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah728",HERE/"analyze_stage583cz3ah7_28_leave_one_class_out.py")
a=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(a)

def third_order(base,one_q,one_r,one_s,two_qr,two_qs,two_rs,three_qrs):
 vals=[base,one_q,one_r,one_s,two_qr,two_qs,two_rs,three_qrs]
 if any(v is None or not math.isfinite(v) for v in vals):
  raise ValueError("all log2 R values must be finite")
 return three_qrs-two_qr-two_qs-two_rs+one_q+one_r+one_s-base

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
  # Cache log2 R maps for the baseline and every exclusion set of orders 1, 2, and 3.
  cache={}; state_info={}
  exclusion_sets=[()]
  for k in (1,2,3):exclusion_sets.extend(itertools.combinations(ids,k))
  for excluded in exclusion_sets:
   ex=set(excluded);selected=[c for c in positive if c["profile_id"] not in ex]
   N=sum(c["multiplicity"]*sum(row[hi] for row in c["matrix"]) for c in selected)
   nw=[sum(c["multiplicity"]*c["matrix"][wi][hi] for c in selected) for wi in range(len(words))]
   logs={};dist={}
   for c in selected:
    cm=sum(row[hi] for row in c["matrix"])
    for wi,w in enumerate(words):
     n=c["matrix"][wi][hi];wm=nw[wi]
     if n>0 and N>0 and wm>0 and cm>0:
      lr=math.log2(n*N/(wm*cm));key=(c["profile_id"],w);logs[key]=lr;dist[key]=abs(lr)
   cache[tuple(excluded)]=logs
   state_info[tuple(excluded)]={"remaining_class_count":len(selected),
    "remaining_component_count":sum(c["multiplicity"] for c in selected),
    "total_mass":N,"near_pairs":sum(d<=a.THRESHOLD for d in dist.values()),
    "near_weighted":sum(byid[k[0]]["multiplicity"] for k,d in dist.items() if d<=a.THRESHOLD)}
  base=cache[()]
  triples=[];all_abs=[];cross_events=entered=exited=0
  target={}
  for q in ids:
   if q not in ("P04","P20","P24","P11","P18","P05","P25"):continue
   others=[x for x in ids if x!=q];vals=[]
   # q is the retained class; the two omitted classes must be distinct from q.
   for r,s in itertools.combinations(others,2):
    logs=cache[tuple(sorted((r,s)))]
    key=(q,a.TARGET)
    if key in logs:vals.append(abs(logs[key]))
   target[q]={"scenarios":len(vals),"expected_scenarios":math.comb(21,2),
    "near_scenarios":sum(x<=a.THRESHOLD for x in vals),
    "outside_scenarios":sum(x>a.THRESHOLD for x in vals),
    "min_distance_bits":min(vals) if vals else None,"max_distance_bits":max(vals) if vals else None,
    "all_scenarios_near":len(vals)==math.comb(21,2) and all(x<=a.THRESHOLD for x in vals)}
  for q,r,s in itertools.combinations(ids,3):
   ex=(q,r,s); triple=cache[ex]
   singles=[cache[(x,)] for x in ex]
   doubles=[cache[tuple(sorted(pair))] for pair in itertools.combinations(ex,2)]
   max_abs=0.;max_witness=None;sum_abs=0.;count=0;near_after=0;near_weighted=0;ent=out=0
   for key,l3 in triple.items():
    if key not in base:continue
    l0=base[key]
    l1=[m.get(key) for m in singles];l2=[m.get(key) for m in doubles]
    if any(v is None for v in l1+l2):continue
    i3=third_order(l0,*l1,*l2,l3);ai=abs(i3)
    count+=1;sum_abs+=ai;all_abs.append(ai)
    if ai>max_abs:
     max_abs=ai;max_witness={"retained_class":key[0],"word":key[1],"signed_third_order_bits":i3}
    was=abs(l0)<=a.THRESHOLD;now=abs(l3)<=a.THRESHOLD
    if now:near_after+=1;near_weighted+=byid[key[0]]["multiplicity"]
    if was!=now:
     if now:ent+=1;entered+=1
     else:out+=1;exited+=1
   state=state_info[ex]
   triples.append({"excluded_classes":list(ex),"remaining_class_count":state["remaining_class_count"],
    "remaining_component_count":state["remaining_component_count"],
    "near_class_word_pairs":near_after,"near_component_cells":near_weighted,
    "entered_pairs":ent,"exited_pairs":out,"crossing_events":ent+out,
    "evaluated_cells":count,"max_abs_third_order_bits":max_abs,
    "max_interaction_cell":max_witness,"sum_abs_third_order_bits":sum_abs,
    "mean_abs_third_order_bits":sum_abs/count if count else 0.0})
   cross_events+=ent+out
  rank3=sorted(triples,key=lambda x:(-x["max_abs_third_order_bits"],-x["crossing_events"],x["excluded_classes"]))
  rankcross=sorted(triples,key=lambda x:(-x["crossing_events"],-x["max_abs_third_order_bits"],x["excluded_classes"]))
  ordered=sorted(all_abs)
  median=ordered[len(ordered)//2] if ordered else 0.
  results[h]={"baseline":{"total_mass":state_info[()]["total_mass"],
    "near_class_word_pairs":state_info[()]["near_pairs"],"near_component_cells":state_info[()]["near_weighted"]},
   "summary":{"class_triple_exclusions":len(triples),"expected_triples":math.comb(22,3),
    "evaluated_third_order_cells":len(all_abs),"crossing_events":cross_events,
    "entered_pairs":entered,"exited_pairs":exited,
    "triples_with_any_crossing":sum(x["crossing_events"]>0 for x in triples),
    "triples_with_nonzero_third_order_residual_gt_1e-12":sum(x["max_abs_third_order_bits"]>1e-12 for x in triples),
    "triples_with_max_residual_gt_0_01_bits":sum(x["max_abs_third_order_bits"]>0.01 for x in triples),
    "triples_with_max_residual_gt_0_1_bits":sum(x["max_abs_third_order_bits"]>0.1 for x in triples),
    "median_abs_third_order_bits":median,
    "max_abs_third_order_bits":rank3[0]["max_abs_third_order_bits"],
    "max_third_order_triple":rank3[0]["excluded_classes"],
    "max_crossing_triple":rankcross[0]["excluded_classes"]},
   "largest_third_order_triples":rank3[:25],"largest_crossing_triples":rankcross[:25],
   "target_word_class_robustness":target,
   "all_triple_scenarios":triples}
 return {"status":"validated","stage":"AH.7.32","target_word":a.TARGET,
  "threshold_bits":a.THRESHOLD,"source_hashes":a.EXPECTED,
  "third_order_definition":"I3(q,r,s;c,w)=f(qrs)-f(qr)-f(qs)-f(rs)+f(q)+f(r)+f(s)-f(empty), f=log2 R after full marginal recomputation.",
  "method":"Exhaust all C(22,3)=1540 unordered triple exclusions per holonomy; cache all 1+22+231+1540 states of exclusion orders zero through three. Compute the third finite difference only for retained positive class-word cells present in all eight states. Boundary crossings compare the triple-exclusion state with the baseline.",
  "interpretation_limit":"Finite deterministic third-order non-additivity in the marginal-recomputed log2 R functional; not causal interaction, inferential significance, a sampling jackknife, isotopy invariance, or universality.",
  "results_by_holonomy":results}
def main():
 p=argparse.ArgumentParser()
 for n in ("ah71","ab","ah716","ah717","ah720"):p.add_argument("--"+n,type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);v=p.parse_args()
 d=analyze(*(a.load_json(getattr(v,n),n) for n in ("ah71","ab","ah716","ah717","ah720")))
 v.output.parent.mkdir(parents=True,exist_ok=True);v.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({h:d["results_by_holonomy"][h]["summary"] for h in a.HOLONOMIES},sort_keys=True))
if __name__=="__main__":main()

# Exhaustive domain: C(22,3)=1,540 unordered triples per holonomy.

# Workflow label aligned with the audited third-order finite-difference statistic.
