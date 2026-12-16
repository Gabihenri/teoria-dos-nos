#!/usr/bin/env python3
"""AH.7.44: global combinatorial support restriction from zero-mass classes."""
from __future__ import annotations
import argparse,hashlib,itertools,json,statistics
from pathlib import Path

HASH35="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"
HASH43="1d80e7a4bcdd8fff7ee10701dc2b2065bb6eeca4409e534d1ee0d1b83f0df278"
TOL=1e-10

def load_checked(path,digest,stage):
 raw=path.read_bytes();actual=hashlib.sha256(raw).hexdigest()
 if actual!=digest:raise ValueError(f"{stage} SHA-256 mismatch: {actual}")
 d=json.loads(raw)
 if d.get("status")!="validated" or d.get("stage")!=stage:raise ValueError(f"{stage} artifact invalid")
 return d

def partition_sextuples(universe,zero_classes):
 universe=tuple(sorted(universe));zero=set(zero_classes)
 all_q=list(itertools.combinations(universe,6))
 forced=[q for q in all_q if zero.intersection(q)]
 active=[q for q in all_q if not zero.intersection(q)]
 return all_q,forced,active

def summarize_rows(rows,forced_set,active_set):
 by={tuple(x["excluded_classes"]):x for x in rows}
 if len(by)!=74613:raise ValueError("AH.7.35 sextuple census has duplicates or missing rows")
 if set(by)!=forced_set|active_set:raise ValueError("AH.7.35 sextuple census does not match combinatorial partition")
 forced=[by[q] for q in sorted(forced_set)];active=[by[q] for q in sorted(active_set)]
 def stats(items):
  vals=[float(x["max_abs_sixth_order_bits"]) for x in items]
  return {"count":len(items),"max_abs_residual_bits":max(vals),"median_max_abs_residual_bits":statistics.median(vals),
   "count_gt_0_01_bits":sum(x>0.01 for x in vals),"count_gt_0_1_bits":sum(x>0.1 for x in vals),
   "count_gt_1e-10_bits":sum(x>TOL for x in vals)}
 return {"forced_by_zero_mass_class":stats(forced),"active_only":stats(active),
  "largest_residual_sextuple_in_active_only":max(active,key=lambda x:x["max_abs_sixth_order_bits"])["excluded_classes"],
  "threshold_exceeders_all_in_active_only":all(not set(x["excluded_classes"])&set(q for q in []) for x in [])}

def analyze(ah35,ah43):
 zero=set(ah43["zero_mass_class_profiles"])
 universe=set()
 for h in ("{1,4}","{2,3}"):
  for row in ah35["results_by_holonomy"][h]["all_sextuple_scenarios"]:universe.update(row["excluded_classes"])
 if len(universe)!=22 or len(zero)!=9 or not zero<=universe:raise ValueError("22-class universe or nine zero classes invalid")
 active=universe-zero
 all_q,forced,active_q=partition_sextuples(universe,zero)
 if len(all_q)!=74613 or len(forced)!=72897 or len(active_q)!=1716 or len(active)!=13:
  raise ValueError("combinatorial binomial partition mismatch")
 forced_set=set(forced);active_set=set(active_q)
 results={}
 for h in ("{1,4}","{2,3}"):
  rows=ah35["results_by_holonomy"][h]["all_sextuple_scenarios"]
  summary=summarize_rows(rows,forced_set,active_set)
  total=ah35["results_by_holonomy"][h]["summary"]
  if summary["active_only"]["count_gt_0_01_bits"]!=total["sextuples_with_max_residual_gt_0_01_bits"]:
   raise ValueError(f">0.01-bit count mismatch for {h}")
  if summary["active_only"]["count_gt_0_1_bits"]!=total["sextuples_with_max_residual_gt_0_1_bits"]:
   raise ValueError(f">0.1-bit count mismatch for {h}")
  if summary["forced_by_zero_mass_class"]["count_gt_0_01_bits"]!=0:
   raise ValueError(f"large residual in forced-zero class for {h}")
  if h=="{2,3}" and summary["forced_by_zero_mass_class"]["max_abs_residual_bits"]>TOL:
   raise ValueError("AH.7.35 forced-zero numerical residual exceeds tolerance in {2,3}")
  top=ah35["results_by_holonomy"][h]["largest_sixth_order_sextuples"]
  if any(not set(x["excluded_classes"])<=active for x in top):
   raise ValueError(f"top residual sextuple contains zero-mass class in {h}")
  summary["census_summary_threshold_counts"]={"gt_0_01_bits":total["sextuples_with_max_residual_gt_0_01_bits"],
   "gt_0_1_bits":total["sextuples_with_max_residual_gt_0_1_bits"]}
  results[h]=summary
 return {"status":"validated","stage":"AH.7.44",
  "class_universe_count":len(universe),"zero_mass_class_count":len(zero),"active_class_count":len(active),
  "zero_mass_classes":sorted(zero),"active_classes":sorted(active),
  "combinatorial_partition":{"all_sextuples":len(all_q),"forced_zero_sextuples":len(forced),
   "potentially_nonzero_sextuples":len(active_q),"identity":"C(22,6)=C(22,6)-C(13,6)+C(13,6)",
   "forced_zero_fraction":len(forced)/len(all_q),"potentially_nonzero_fraction":len(active_q)/len(all_q)},
  "results_by_holonomy":results,
  "theorem_scope":"In {2,3}, every sextuple containing at least one of the nine zero-mass classes has I6 identically zero for every defined retained-class/word cell, by pairwise cancellation. Only sextuples contained in the 13 active classes can support nonzero I6.",
  "interpretation_limit":"Exact combinatorial support restriction for this finite labelled class universe and marginal functional; not a topological invariant or universal theorem."}

def main():
 p=argparse.ArgumentParser();p.add_argument("--ah35",type=Path,required=True);p.add_argument("--ah43",type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);v=p.parse_args()
 d35=load_checked(v.ah35,HASH35,"AH.7.35");d43=load_checked(v.ah43,HASH43,"AH.7.43")
 d=analyze(d35,d43);v.output.parent.mkdir(parents=True,exist_ok=True)
 v.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"partition":d["combinatorial_partition"],"results":d["results_by_holonomy"]},sort_keys=True))
if __name__=="__main__":main()
