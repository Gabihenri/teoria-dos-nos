#!/usr/bin/env python3
"""Interclass recurrence of dominant components in AH.7.12, stage AH.7.13."""
from __future__ import annotations
import argparse, json
from collections import defaultdict
from itertools import combinations
from pathlib import Path

GROUPS=("global","positive_local_MI_group","zero_local_MI_complement")
SIGNS=("positive","negative_absolute")
DIRECTIONS=("H_1_4_excess","H_2_3_excess")
CUTS=(1,5,10)

def jaccard(a,b):
    a,b=set(a),set(b)
    return len(a&b)/len(a|b) if a|b else None

def summarize_pairs(values):
    if not values:
        return {"pair_count":0,"mean":None,"median":None,"minimum":None,"maximum":None}
    ordered=sorted(values); n=len(ordered)
    med=ordered[n//2] if n%2 else (ordered[n//2-1]+ordered[n//2])/2
    return {"pair_count":n,"mean":sum(ordered)/n,"median":med,"minimum":ordered[0],"maximum":ordered[-1]}

def analyze_slice(group,sign,direction,entries):
    eligible=[]
    for cls in entries:
        result=cls.get("signs",{}).get(sign)
        if not result or not result.get("defined"): continue
        dd=result.get("directional_discrepancy") or {}
        record=dd.get(direction)
        if not record or record.get("support_count",0)<=0: continue
        top=record.get("top_components",[])
        if not top: continue
        roots=[x["component_root"] for x in top]
        masses=[float(x["discrepancy_mass"]) for x in top]
        if len(roots)!=len(set(roots)): raise ValueError("duplicate root inside class ranking")
        if len(roots)>10: raise ValueError("AH.7.12 ranking exceeds top-10")
        if any(m<=0 for m in masses): raise ValueError("nonpositive ranked discrepancy mass")
        if masses!=sorted(masses,reverse=True):
            # Equal masses are ordered by component_root in the AH.7.12 artifact.
            if any(masses[i]<masses[i+1] for i in range(len(masses)-1)):
                raise ValueError("top components not sorted by discrepancy mass")
        eligible.append({"class_index":cls["class_index"],"canonical_word":cls["canonical_word"],
          "support_count":record["support_count"],"roots":roots,"masses":masses,
          "top_k_shares":record.get("top_k_shares",{})})
    n=len(eligible)
    counts=defaultdict(lambda:{"top1":0,"top5":0,"top10":0,"ranks":[],"class_words":[],"mass_by_class":[]})
    for row in eligible:
        for rank,(root,mass) in enumerate(zip(row["roots"],row["masses"]),start=1):
            rec=counts[root]
            if rank==1: rec["top1"]+=1
            if rank<=5: rec["top5"]+=1
            if rank<=10: rec["top10"]+=1
            rec["ranks"].append(rank); rec["class_words"].append(row["canonical_word"])
            rec["mass_by_class"].append(mass)
    recurrence=[]
    for root,rec in counts.items():
        recurrence.append({"component_root":root,"classes_top1":rec["top1"],"classes_top5":rec["top5"],
          "classes_top10":rec["top10"],"frequency_top1":rec["top1"]/n if n else None,
          "frequency_top5":rec["top5"]/n if n else None,"frequency_top10":rec["top10"]/n if n else None,
          "mean_rank_when_top10":sum(rec["ranks"])/len(rec["ranks"]),
          "median_rank_when_top10":sorted(rec["ranks"])[len(rec["ranks"])//2] if len(rec["ranks"])%2 else
            (sorted(rec["ranks"])[len(rec["ranks"])//2-1]+sorted(rec["ranks"])[len(rec["ranks"])//2])/2,
          "classes":[{"canonical_word":w,"discrepancy_mass":m} for w,m in zip(rec["class_words"],rec["mass_by_class"])]})
    recurrence.sort(key=lambda x:(-x["classes_top1"],-x["classes_top5"],-x["classes_top10"],x["mean_rank_when_top10"],x["component_root"]))
    pairwise=[]
    for a,b in combinations(eligible,2):
        value=jaccard(a["roots"],b["roots"])
        pairwise.append({"class_a":a["canonical_word"],"class_b":b["canonical_word"],"jaccard_top10":value})
    return {"eligible_class_count":n,"eligible_classes":[{"class_index":x["class_index"],"canonical_word":x["canonical_word"],
       "directional_support_count":x["support_count"],"top10_roots":x["roots"],"top_k_shares":x["top_k_shares"]} for x in eligible],
       "root_recurrence":recurrence,"recurrent_in_at_least_two_classes":[x for x in recurrence if x["classes_top10"]>=2],
       "pairwise_top10_jaccard":summarize_pairs([x["jaccard_top10"] for x in pairwise if x["jaccard_top10"] is not None]),
       "pairwise_details":pairwise,
       "cutoff_note":"Top-10 ties follow deterministic component_root ordering in AH.7.12; recurrence is conditional on the published top-10 lists."}

def analyze(data):
    if data.get("status")!="validated": raise ValueError("input AH.7.12 artifact is not validated")
    groups=data.get("groups",{})
    if set(groups)!=set(GROUPS): raise ValueError("unexpected AH.7.12 group partition")
    output={}
    for group in GROUPS:
        classes=groups[group].get("classes",[])
        output[group]={}
        for sign in SIGNS:
            output[group][sign]={}
            for direction in DIRECTIONS:
                output[group][sign][direction]=analyze_slice(group,sign,direction,classes)
    return {"status":"validated","source_artifact":"AH.7.12 run 49907830471 / artifact 17050577051",
      "method":"Count recurrence of component_root among classwise top-1/top-5/top-10 directional discrepancy lists; compute pairwise Jaccard of top-10 sets.",
      "groups":output,
      "interpretation_limit":"Finite-census descriptive ranking recurrence only. Groups are nested, top-10 truncated, and no IID inference, significance, causality, or topological invariance is implied."}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("input",type=Path); ap.add_argument("--output",type=Path)
    args=ap.parse_args(); payload=json.dumps(analyze(json.loads(args.input.read_text())),indent=2,sort_keys=True)+"\n"
    if args.output: args.output.parent.mkdir(parents=True,exist_ok=True); args.output.write_text(payload)
    else: print(payload,end="")
if __name__=="__main__": main()
