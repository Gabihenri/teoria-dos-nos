#!/usr/bin/env python3
"""AH.7.31: pairwise class-deletion interactions at the R=1 boundary."""
from __future__ import annotations
import argparse, importlib.util, itertools, json, math
from pathlib import Path
HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah728",HERE/"analyze_stage583cz3ah7_28_leave_one_class_out.py")
a=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(a)
def logR(row):
 if row["R"] is None or row["R"]<=0: raise ValueError("R must be positive")
 return math.log2(row["R"])
def interaction(base,one_q,one_r,two_qr):
 return (logR(two_qr)-logR(base))-(logR(one_q)-logR(base))-(logR(one_r)-logR(base))
def analyze(ah71,ab,ah716,ah717,ah720):
 if ah720.get("status")!="validated": raise ValueError("AH.7.20 invalid")
 classes=a.ah727.ah718.prepare_classes(ah71,ab,ah716,ah717)
 words=ah720["D8_class_order"]
 positive=[c for c in classes if sum(map(sum,c["matrix"]))>0]
 if len(positive)!=22 or sum(c["multiplicity"] for c in positive)!=20909 or len(words)!=30: raise ValueError("source partition mismatch")
 ids=sorted(c["profile_id"] for c in positive)
 out={}
 for hi,h in enumerate(a.HOLONOMIES):
  _,N0,nw0,base_rows=a.census(positive,words,hi)
  base={(r["profile_id"],r["word"]):r for r in base_rows}
  single={}
  for q in ids:
   _,_,_,rows=a.census(positive,words,hi,q)
   single[q]={(r["profile_id"],r["word"]):r for r in rows}
  pairs=[]; aggregate={}
  crossing_events=0; entered=exited=0
  near_baseline={(k) for k,r in base.items() if r["R"] is not None and r["R"]>0 and r["distance_bits"]<=a.THRESHOLD}
  baseline_weight=sum(base[k]["multiplicity"] for k in near_baseline)
  for q,rid in itertools.combinations(ids,2):
   selected=[c for c in positive if c["profile_id"] not in (q,rid)]
   N2=sum(c["multiplicity"]*sum(row[hi] for row in c["matrix"]) for c in selected)
   nw2=[sum(c["multiplicity"]*c["matrix"][wi][hi] for c in selected) for wi in range(len(words))]
   two={}
   for c in selected:
    cm=sum(row[hi] for row in c["matrix"])
    for wi,w in enumerate(words):
     n=c["matrix"][wi][hi];wm=nw2[wi]
     R=None if N2==0 or wm==0 or cm==0 else n*N2/(wm*cm)
     two[(c["profile_id"],w)]={"profile_id":c["profile_id"],"word":w,"multiplicity":c["multiplicity"],"R":R,
       "distance_bits":abs(math.log2(R)) if R is not None and R>0 else None}
   interactions=[]; max_interaction=0.; max_interaction_cell=None; sum_abs=0.; near_after=[]; pair_enter=pair_exit=0
   for key,z2 in two.items():
    b=base[key];q1=single[q][key];r1=single[rid][key]
    if any(z["R"] is None or z["R"]<=0 for z in (b,q1,r1,z2)): continue
    eps=interaction(b,q1,r1,z2);ae=abs(eps);sum_abs+=ae
    if ae>max_interaction: max_interaction=ae;max_interaction_cell={"retained_class":key[0],"word":key[1],"signed_interaction_bits":eps}
    was=b["distance_bits"]<=a.THRESHOLD;now=z2["distance_bits"]<=a.THRESHOLD
    if was!=now:
     crossing_events+=1
     if now: pair_enter+=1;entered+=1
     else: pair_exit+=1;exited+=1
    if now: near_after.append(key)
    interactions.append(eps)
   pair_info={"excluded_classes":[q,rid],"remaining_class_count":len(selected),
    "remaining_component_count":sum(c["multiplicity"] for c in selected),
    "near_class_word_pairs":len(near_after),
    "near_component_cells":sum(two[k]["multiplicity"] for k in near_after),
    "entered_pairs":pair_enter,"exited_pairs":pair_exit,
    "crossing_events":pair_enter+pair_exit,
    "max_abs_interaction_bits":max_interaction,"max_interaction_cell":max_interaction_cell,
    "sum_abs_interaction_bits":sum_abs,
    "mean_abs_interaction_bits":sum_abs/len(interactions) if interactions else 0.0}
   pairs.append(pair_info)
   aggregate[(q,rid)]=pair_info
  ranked_inter=sorted(pairs,key=lambda x:(-x["max_abs_interaction_bits"],-x["crossing_events"],x["excluded_classes"]))
  ranked_cross=sorted(pairs,key=lambda x:(-x["crossing_events"],-x["max_abs_interaction_bits"],x["excluded_classes"]))
  target={}
  for pid in ("P04","P20","P24","P11","P18","P05","P25"):
   if pid not in ids: continue
   vals=[]
   for other in ids:
    if other==pid:continue
    selected=[c for c in positive if c["profile_id"] not in (pid,other)]
    _,_,_,rr=a.census(positive,words,hi,pid) if False else (None,None,None,None)
    # direct double-exclusion target cell for each D8 word
    N=sum(c["multiplicity"]*sum(row[hi] for row in c["matrix"]) for c in selected)
    nw=[sum(c["multiplicity"]*c["matrix"][wi][hi] for c in selected) for wi in range(len(words))]
    c=next(x for x in positive if x["profile_id"]==pid);cm=sum(row[hi] for row in c["matrix"])
    wi=words.index(a.TARGET);n=c["matrix"][wi][hi]
    R=n*N/(nw[wi]*cm) if N and nw[wi] and cm else None
    if R is not None and R>0: vals.append({"other_excluded":other,"R":R,"distance_bits":abs(math.log2(R))})
   target[pid]={"scenarios":len(vals),"near_scenarios":sum(x["distance_bits"]<=a.THRESHOLD for x in vals),
    "outside_scenarios":sum(x["distance_bits"]>a.THRESHOLD for x in vals),
    "min_distance_bits":min(x["distance_bits"] for x in vals),
    "max_distance_bits":max(x["distance_bits"] for x in vals),
    "all_scenarios_near":all(x["distance_bits"]<=a.THRESHOLD for x in vals)}
  out[h]={"baseline":{"total_mass":N0,"near_class_word_pairs":len(near_baseline),
      "near_component_cells":baseline_weight},
    "summary":{"class_pair_exclusions":len(pairs),"class_pair_exclusions_expected":231,
      "pairwise_enter_events":entered,"pairwise_exit_events":exited,
      "pairwise_crossing_events":crossing_events,
      "pairs_with_any_crossing":sum(x["crossing_events"]>0 for x in pairs),
      "max_abs_interaction_bits":max(x["max_abs_interaction_bits"] for x in pairs),
      "median_pair_max_interaction_bits":sorted(x["max_abs_interaction_bits"] for x in pairs)[len(pairs)//2],
      "max_abs_interaction_pair":ranked_inter[0]["excluded_classes"],
      "max_crossing_pair":ranked_cross[0]["excluded_classes"]},
    "largest_interaction_pairs":ranked_inter[:20],
    "largest_crossing_pairs":ranked_cross[:20],
    "target_word_class_robustness":target,
    "all_pair_scenarios":pairs}
 return {"status":"validated","stage":"AH.7.31","threshold_bits":a.THRESHOLD,
  "source_hashes":a.EXPECTED,
  "method":"All 231 unordered pairs of exact-class deletions are evaluated per holonomy. For every retained class-word cell, the pairwise interaction is Delta(q,r)-Delta(q)-Delta(r) in log2 R. Counts are also reported once per class-word pair and weighted by multiplicity.",
  "interaction_definition":"I(q,r;c,w)=log2 R^(-q,-r)-log2 R^(-q)-log2 R^(-r)+log2 R.",
  "interpretation_limit":"Finite deterministic two-class sensitivity census; interaction is algebraic non-additivity under global marginal recomputation, not causal interaction, inferential significance, isotopy invariance, or universality.",
  "results_by_holonomy":out}
def main():
 p=argparse.ArgumentParser()
 for n in ("ah71","ab","ah716","ah717","ah720"):p.add_argument("--"+n,type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);v=p.parse_args()
 d=analyze(*(a.load_json(getattr(v,n),n) for n in ("ah71","ab","ah716","ah717","ah720")))
 v.output.parent.mkdir(parents=True,exist_ok=True);raw=json.dumps(d,indent=2,sort_keys=True)+"\n";v.output.write_text(raw)
 print(json.dumps({h:d["results_by_holonomy"][h]["summary"] for h in a.HOLONOMIES},sort_keys=True))
if __name__=="__main__":main()

# Exhaustive domain: C(22,2)=231 unordered class pairs per holonomy.
