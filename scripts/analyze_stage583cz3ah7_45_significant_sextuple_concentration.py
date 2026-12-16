#!/usr/bin/env python3
"""AH.7.45: concentration of significant sextuples from a verified AH.7.35 extract."""
from __future__ import annotations
import argparse,hashlib,itertools,json
from collections import Counter
from pathlib import Path

EXPECTED_MANIFEST_SHA="c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595"
EXPECTED_SOURCE_SHA="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"
ACTIVE_CLASSES=("P01","P04","P05","P09","P10","P11","P13","P17","P18","P20","P23","P24","P25")
ZERO_CLASSES=("P03","P06","P08","P12","P15","P19","P21","P22","P26")
QSTAR=("P04","P05","P11","P18","P20","P24")
THRESHOLDS=("0.01","0.1")
EXPECTED_COUNTS={"{1,4}":{"0.01":48,"0.1":8},"{2,3}":{"0.01":45,"0.1":2}}

def load_checked(path):
 raw=path.read_bytes()
 actual=hashlib.sha256(raw).hexdigest()
 if actual!=EXPECTED_MANIFEST_SHA:raise ValueError(f"AH.7.35 extract SHA-256 mismatch: {actual}")
 d=json.loads(raw)
 if d.get("stage")!="AH.7.35-derived-significant-sextuple-manifest" or d.get("source_sha256")!=EXPECTED_SOURCE_SHA:
  raise ValueError("manifest provenance mismatch")
 return d

def summarize_sets(sextuples):
 qs=[tuple(sorted(q)) for q in sextuples]
 if len(set(qs))!=len(qs):raise ValueError("duplicate significant sextuple")
 cf=Counter(c for q in qs for c in q)
 pf=Counter(p for q in qs for p in itertools.combinations(q,2))
 return {"count":len(qs),"sextuples":[list(q) for q in qs],
  "class_frequency":[{"class":c,"count":cf[c]} for c in sorted(cf,key=lambda z:(-cf[z],z))],
  "pair_frequency":[{"pair":list(p),"count":n} for p,n in sorted(pf.items(),key=lambda z:(-z[1],z[0]))[:20]],
  "qstar_present":QSTAR in qs,
  "all_sextuples_inside_active_universe":all(set(q)<=set(ACTIVE_CLASSES) for q in qs)}

def compare(a,b):
 A={tuple(x) for x in a["sextuples"]};B={tuple(x) for x in b["sextuples"]}
 union=A|B;inter=A&B
 return {"intersection_count":len(inter),"only_{1,4}_count":len(A-B),"only_{2,3}_count":len(B-A),
  "union_count":len(union),"jaccard":len(inter)/len(union) if union else 1.0,
  "intersection_sextuples":[list(x) for x in sorted(inter)],
  "only_{1,4}_sextuples":[list(x) for x in sorted(A-B)],
  "only_{2,3}_sextuples":[list(x) for x in sorted(B-A)]}

def analyze(manifest):
 if len(ACTIVE_CLASSES)!=13 or len(ZERO_CLASSES)!=9 or set(ACTIVE_CLASSES)&set(ZERO_CLASSES):raise ValueError("invalid active/zero partition")
 if len(list(itertools.combinations(ACTIVE_CLASSES,6)))!=1716:raise ValueError("C(13,6) mismatch")
 if manifest.get("active_classes")!=list(ACTIVE_CLASSES):raise ValueError("manifest active classes mismatch")
 results={}
 for h in ("{1,4}","{2,3}"):
  results[h]={"scenario_count":74613,"active_universe_count":1716,"significant_by_threshold":{}}
  for t in THRESHOLDS:
   qs=manifest["thresholds"][h][t]
   if len(qs)!=EXPECTED_COUNTS[h][t]:raise ValueError(f"threshold count mismatch {h}/{t}")
   if any(len(q)!=6 or not set(q)<=set(ACTIVE_CLASSES) for q in qs):raise ValueError("significant sextuple outside active universe")
   z=summarize_sets(qs)
   if not z["all_sextuples_inside_active_universe"]:raise ValueError("active universe containment failed")
   results[h]["significant_by_threshold"][t]=z
 comparisons={t:compare(results["{1,4}"]["significant_by_threshold"][t],results["{2,3}"]["significant_by_threshold"][t]) for t in THRESHOLDS}
 return {"status":"validated","stage":"AH.7.45","source_sha256":EXPECTED_SOURCE_SHA,
  "manifest_sha256":EXPECTED_MANIFEST_SHA,"provenance":"Compact extract generated from the downloaded and SHA-256-verified AH.7.35 full-census artifact; full original JSON is 137.7 MB and its expired Actions artifact is no longer available to workflow download. Exact significant sextuple lists are preserved here.",
  "active_classes":list(ACTIVE_CLASSES),"zero_mass_classes":list(ZERO_CLASSES),
  "combinatorial_counts":{"all_sextuples":74613,"active_sextuples":1716,"forced_zero_sextuples":72897},
  "thresholds_bits":[0.01,0.1],"results_by_holonomy":results,
  "cross_holonomy_comparison":comparisons,
  "interpretation_limit":"Class and pair frequencies are combinatorial participation counts, not causal effects or inferential statistics. Thresholds are operational; scope is the labelled finite 22-class census."}

def main():
 p=argparse.ArgumentParser();p.add_argument("--manifest",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
 d=analyze(load_checked(a.manifest));a.output.parent.mkdir(parents=True,exist_ok=True)
 a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"comparisons":{t:{k:v[k] for k in ("intersection_count","only_{1,4}_count","only_{2,3}_count","jaccard")} for t,v in d["cross_holonomy_comparison"].items()}},sort_keys=True))
if __name__=="__main__":main()
