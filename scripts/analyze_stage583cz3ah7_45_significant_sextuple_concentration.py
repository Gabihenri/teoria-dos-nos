#!/usr/bin/env python3
"""AH.7.45: combinatorial concentration of significant sixth-order sextuples."""
from __future__ import annotations
import argparse,hashlib,itertools,json
from collections import Counter
from pathlib import Path

EXPECTED_SHA="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"
ALL_CLASSES=tuple(f"P{i:02d}" for i in range(1,27) if i not in (2,7,12,14))
# Explicit certified partition from AH.7.43: 9 zero-mass classes; 13 active classes.
ZERO_CLASSES=("P03","P06","P08","P12","P15","P19","P21","P22","P26")
ACTIVE_CLASSES=("P01","P04","P05","P09","P10","P11","P13","P17","P18","P20","P23","P24","P25")
QSTAR=("P04","P05","P11","P18","P20","P24")
THRESHOLDS=(0.01,0.1)
EXPECTED_COUNTS={"{1,4}":{0.01:48,0.1:8},"{2,3}":{0.01:45,0.1:2}}

def load_checked(path):
 raw=path.read_bytes()
 actual=hashlib.sha256(raw).hexdigest()
 if actual!=EXPECTED_SHA:raise ValueError(f"AH.7.35 SHA-256 mismatch: {actual}")
 d=json.loads(raw)
 if d.get("status")!="validated" or d.get("stage")!="AH.7.35":raise ValueError("invalid AH.7.35 source")
 return d

def summarize_sets(scenarios,threshold):
 chosen=[tuple(sorted(x["excluded_classes"])) for x in scenarios if float(x["max_abs_sixth_order_bits"])>threshold]
 if len(set(chosen))!=len(chosen):raise ValueError("duplicate significant sextuple")
 class_counts=Counter(c for q in chosen for c in q)
 pair_counts=Counter(p for q in chosen for p in itertools.combinations(q,2))
 return {"count":len(chosen),"sextuples":[list(q) for q in chosen],
  "class_frequency":[{"class":c,"count":class_counts[c]} for c in sorted(class_counts,key=lambda z:(-class_counts[z],z))],
  "pair_frequency":[{"pair":list(p),"count":n} for p,n in sorted(pair_counts.items(),key=lambda z:(-z[1],z[0]))[:20]],
  "qstar_present":QSTAR in chosen,
  "all_sextuples_inside_active_universe":all(set(q)<=set(ACTIVE_CLASSES) for q in chosen)}
def compare(a,b):
 A={tuple(x) for x in a["sextuples"]};B={tuple(x) for x in b["sextuples"]}
 union=A|B;inter=A&B
 return {"intersection_count":len(inter),"only_{1,4}_count":len(A-B),"only_{2,3}_count":len(B-A),
  "union_count":len(union),"jaccard":len(inter)/len(union) if union else 1.0,
  "intersection_sextuples":[list(x) for x in sorted(inter)],
  "only_{1,4}_sextuples":[list(x) for x in sorted(A-B)],
  "only_{2,3}_sextuples":[list(x) for x in sorted(B-A)]}

def analyze(data):
 if len(ACTIVE_CLASSES)!=13 or len(ZERO_CLASSES)!=9 or set(ACTIVE_CLASSES)&set(ZERO_CLASSES):raise ValueError("invalid certified active/zero partition")
 if len(list(itertools.combinations(ACTIVE_CLASSES,6)))!=1716:raise ValueError("C(13,6) mismatch")
 result={}
 for h,v in data["results_by_holonomy"].items():
  scenarios=v["all_sextuple_scenarios"]
  if len(scenarios)!=74613:raise ValueError("expected all 74,613 sextuples")
  keys=[tuple(sorted(x["excluded_classes"])) for x in scenarios]
  if len(set(keys))!=74613:raise ValueError("duplicate or missing sextuple")
  if sum(set(q)<=set(ACTIVE_CLASSES) for q in keys)!=1716:raise ValueError("active sextuple universe mismatch")
  thresholds={}
  for t in THRESHOLDS:
   z=summarize_sets(scenarios,t)
   if z["count"]!=EXPECTED_COUNTS[h][t]:raise ValueError(f"AH.7.35 threshold count mismatch: {h}, {t}")
   if not z["all_sextuples_inside_active_universe"]:raise ValueError("significant sextuple outside active universe")
   thresholds[str(t)]=z
  result[h]={"scenario_count":len(scenarios),"active_universe_count":1716,"significant_by_threshold":thresholds}
 comparisons={}
 for t in THRESHOLDS:
  comparisons[str(t)]=compare(result["{1,4}"]["significant_by_threshold"][str(t)],result["{2,3}"]["significant_by_threshold"][str(t)])
 return {"status":"validated","stage":"AH.7.45","source_sha256":EXPECTED_SHA,
  "active_classes":list(ACTIVE_CLASSES),"zero_mass_classes":list(ZERO_CLASSES),
  "combinatorial_counts":{"all_sextuples":74613,"active_sextuples":1716,"forced_zero_sextuples":72897},
  "thresholds_bits":list(THRESHOLDS),"results_by_holonomy":result,
  "cross_holonomy_comparison":comparisons,
  "interpretation_limit":"Class and pair frequencies are combinatorial participation counts, not causal effects or inferential statistics. Thresholds are operational; scope is the labelled finite 22-class census."}

def main():
 p=argparse.ArgumentParser();p.add_argument("--ah735",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
 d=analyze(load_checked(a.ah735));a.output.parent.mkdir(parents=True,exist_ok=True)
 a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"comparisons":{t:{k:v[k] for k in ("intersection_count","only_{1,4}_count","only_{2,3}_count","jaccard")} for t,v in d["cross_holonomy_comparison"].items()}},sort_keys=True))
if __name__=="__main__":main()
