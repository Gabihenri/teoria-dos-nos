#!/usr/bin/env python3
"""AH.7.43: exact pairwise cancellation caused by zero-mass inserted classes."""
from __future__ import annotations
import argparse,hashlib,importlib.util,itertools,json
from fractions import Fraction
from pathlib import Path

HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah736",HERE/"analyze_stage583cz3ah7_36_extreme_sixth_order_provenance.py")
ah736=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah736)
base=ah736.base
HASH42="b9b934ce307d775112d84e2071d09430ab4c1db162d0bc0245d63bbffdb54cd1"
HASH37="64ad586ed138dfd49c31ecb2ed5323837f3f5a8fcb0c600fb2194e21e868663b"
TARGET_CLASS="P13";TARGET_WORD="11111111"

def load_checked(path,digest,stage):
 raw=path.read_bytes();actual=hashlib.sha256(raw).hexdigest()
 if actual!=digest:raise ValueError(f"{stage} SHA-256 mismatch: {actual}")
 d=json.loads(raw)
 if d.get("status")!="validated" or d.get("stage")!=stage:raise ValueError(f"{stage} artifact invalid")
 return d

def ratio_from_counts(counts):
 n,N,nw,cm=counts
 return Fraction(n*N,nw*cm)

def pairwise_compare(Q,added,ratio_cache):
 others=tuple(x for x in Q if x!=added)
 if len(others)!=5 or added not in Q:raise ValueError("invalid one-swap sextuple")
 equal=0;unequal=0
 for k in range(6):
  for E in itertools.combinations(others,k):
   E0=tuple(sorted(E));E1=tuple(sorted(E+(added,)))
   if ratio_cache[E0]==ratio_cache[E1]:equal+=1
   else:unequal+=1
 return {"equal_pairs":equal,"unequal_pairs":unequal,"total_pairs":equal+unequal,
  "pairwise_cancellation_identity":equal==32 and unequal==0}

def support_summary(positive,words):
 out={}
 for c in positive:
  pid=c["profile_id"];support=[]
  for wi,w in enumerate(words):
   for hi,h in enumerate(base.HOLONOMIES):
    value=int(c["matrix"][wi][hi])
    if value>0:support.append({"word":w,"holonomy":h,"count":value})
  out[pid]={"support_cell_count":len(support),"support_cells":support,
   "mass_h14":sum(int(row[0]) for row in c["matrix"]),
   "mass_h23":sum(int(row[1]) for row in c["matrix"])}
 return out

def analyze(inputs,ah37,ah42):
 classes=base.ah727.ah718.prepare_classes(inputs[0],inputs[1],inputs[2],inputs[3])
 words=inputs[4].get("D8_class_order")
 if inputs[4].get("status")!="validated" or TARGET_WORD not in words:raise ValueError("AH.7.20 invalid")
 positive=sorted((c for c in classes if sum(map(sum,c["matrix"]))>0),key=lambda c:c["profile_id"])
 if len(positive)!=22:raise ValueError("expected 22 positive classes")
 support=support_summary(positive,words)
 zero_classes=set(ah42["results_by_holonomy"]["{2,3}"]["unit_products_by_added_class"])
 expected={"P03","P06","P08","P12","P15","P19","P21","P22","P26"}
 if zero_classes!=expected:raise ValueError(f"AH.7.42 zero class set mismatch: {zero_classes}")
 for pid in expected:
  x=support[pid]
  if x["support_cell_count"]!=1 or x["mass_h23"]!=0 or x["mass_h14"]<=0:
   raise ValueError(f"support-one/h23-zero signature failed for {pid}")
  if x["support_cells"][0]["holonomy"]!="{1,4}":raise ValueError(f"unique support not in {1,4} for {pid}")
 wi=words.index(TARGET_WORD);results={}
 for hi,h in enumerate(base.HOLONOMIES):
  rows=ah37["results_by_holonomy"][h]["neighbor_rows_ranked_by_fixed_witness_abs"]
  qlist=[tuple(x["excluded_classes"]) for x in rows]
  needed={tuple(sorted(E)) for Q in qlist for k in range(6) for E in itertools.combinations(Q,k)}
  counts={}
  for E in sorted(needed,key=lambda z:(len(z),z)):
   excluded=set(E);selected=[c for c in positive if c["profile_id"] not in excluded]
   N=sum(int(c["multiplicity"])*sum(int(row[hi]) for row in c["matrix"]) for c in selected)
   nw=sum(int(c["multiplicity"])*int(c["matrix"][wi][hi]) for c in selected)
   target=next(c for c in positive if c["profile_id"]==TARGET_CLASS)
   cm=sum(int(row[hi]) for row in target["matrix"]);n=int(target["matrix"][wi][hi])
   if min(n,N,nw,cm)<=0:raise ValueError(f"undefined marginal for {h}/{E}")
   counts[E]=ratio_from_counts((n,N,nw,cm))
  ratio_cache=counts
  unit_by_added=ah42["results_by_holonomy"][h]["unit_products_by_added_class"]
  cell_results=[];equal_total=0;unequal_total=0
  for src in rows:
   Q=tuple(src["excluded_classes"]);added=src["added_class"]
   pairs=pairwise_compare(Q,added,ratio_cache)
   expected_unit=src["fixed_witness_signed_I6_bits"].strip() in ("0","0.0")
   if h=="{2,3}":
    exact_unit=added in unit_by_added
    if exact_unit!=(pairs["pairwise_cancellation_identity"]):
     raise ValueError(f"pairwise identity/product status mismatch {h}/{Q}")
   else:
    exact_unit=False
    if pairs["pairwise_cancellation_identity"]:
     raise ValueError(f"unexpected pairwise identity in {h}/{Q}")
   equal_total+=pairs["equal_pairs"];unequal_total+=pairs["unequal_pairs"]
   cell_results.append({"removed_class":src["removed_from_center"],"added_class":added,
    "excluded_classes":list(Q),"pairwise":pairs,"exact_unit_product_AH42":exact_unit})
  by_added={}
  for pid in sorted({x["added_class"] for x in cell_results}):
   group=[x for x in cell_results if x["added_class"]==pid]
   by_added[pid]={"cell_count":len(group),"equal_pairs":sum(x["pairwise"]["equal_pairs"] for x in group),
    "unequal_pairs":sum(x["pairwise"]["unequal_pairs"] for x in group),
    "cells_with_32_of_32_equal_pairs":sum(x["pairwise"]["pairwise_cancellation_identity"] for x in group)}
  results[h]={"cell_count":len(cell_results),"pair_comparisons":len(cell_results)*32,
   "equal_pair_count":equal_total,"unequal_pair_count":unequal_total,
   "cells_with_pairwise_identity":sum(x["pairwise"]["pairwise_cancellation_identity"] for x in cell_results),
   "cells_without_pairwise_identity":sum(not x["pairwise"]["pairwise_cancellation_identity"] for x in cell_results),
   "by_added_class":by_added,"cell_results":cell_results}
 return {"status":"validated","stage":"AH.7.43",
  "method":"For each one-swap cell Q=C-r+a, compare exact reduced rational R(E) and R(E∪{a}) for all 32 subsets E of Q\{a}. If a has zero mass in a holonomy, every pair must match exactly and cancel with opposite finite-difference signs.",
  "sources":{"ah37_sha256":HASH37,"ah42_sha256":HASH42},
  "zero_mass_class_profiles":{pid:support[pid] for pid in sorted(expected)},
  "target":{"retained_class":TARGET_CLASS,"word":TARGET_WORD},
  "results_by_holonomy":results,
  "interpretation_limit":"Pairwise cancellation is an exact consequence of zero mass in the specified labelled holonomy and marginal functional; not a topological invariant or universal theorem."}

def main():
 p=argparse.ArgumentParser()
 for n in ("ah71","ab","ah716","ah717","ah720"):p.add_argument("--"+n,type=Path,required=True)
 p.add_argument("--ah37",type=Path,required=True);p.add_argument("--ah42",type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);v=p.parse_args()
 d37=load_checked(v.ah37,HASH37,"AH.7.37");d42=load_checked(v.ah42,HASH42,"AH.7.42")
 src=[base.load_json(getattr(v,n),n) for n in ("ah71","ab","ah716","ah717","ah720")]
 d=analyze(src,d37,d42);v.output.parent.mkdir(parents=True,exist_ok=True)
 v.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"pairwise":{h:{"equal":d["results_by_holonomy"][h]["equal_pair_count"],"unequal":d["results_by_holonomy"][h]["unequal_pair_count"],"identity_cells":d["results_by_holonomy"][h]["cells_with_pairwise_identity"]} for h in base.HOLONOMIES}},sort_keys=True))
if __name__=="__main__":main()
