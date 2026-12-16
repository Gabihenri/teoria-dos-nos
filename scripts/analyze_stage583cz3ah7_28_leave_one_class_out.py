#!/usr/bin/env python3
"""AH.7.28: leave-one-exact-class-out influence audit with full marginal recomputation."""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, math
from pathlib import Path

EXPECTED={
 "ah71":"42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87",
 "ab":"52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1",
 "ah716":"b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206",
 "ah717":"68f84e025d509e949ad634f284c957a9df1582a618883943cc26c7fe37a3801c",
 "ah720":"22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8",
}
HOLONOMIES=("{1,4}","{2,3}")
TARGET="11111111"
THRESHOLD=0.10
HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah727",HERE/"analyze_stage583cz3ah7_27_full_word_concentration.py")
ah727=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah727)

def load_json(path,key):
 raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
 if digest!=EXPECTED[key]:raise ValueError(f"{key} SHA-256 mismatch: {digest}")
 return json.loads(raw)

def census(classes,words,hi,omit=None):
 selected=[c for c in classes if c["profile_id"]!=omit]
 N=sum(c["multiplicity"]*sum(row[hi] for row in c["matrix"]) for c in selected)
 nw=[sum(c["multiplicity"]*c["matrix"][w][hi] for c in selected) for w in range(len(words))]
 rows=[]
 for c in selected:
  cm=sum(row[hi] for row in c["matrix"])
  for wi,w in enumerate(words):
   n=c["matrix"][wi][hi];wm=nw[wi]
   R=None if N==0 or wm==0 or cm==0 else n*N/(wm*cm)
   rows.append({"profile_id":c["profile_id"],"class_label":c["exact_class_label"],
    "multiplicity":c["multiplicity"],"word":w,"n_joint":n,"N_total":N,
    "n_word":wm,"n_component":cm,"R":R,
    "distance_bits":abs(math.log2(R)) if R is not None and R>0 else None})
 return selected,N,nw,rows

def metrics(rows,words,threshold=THRESHOLD):
 out={}
 for w in words:
  z=[x for x in rows if x["word"]==w and x["R"] is not None and x["R"]>0 and x["distance_bits"]<=threshold]
  out[w]={"component_weighted_count":sum(x["multiplicity"] for x in z),
   "class_deduplicated_count":len(z),
   "class_ids":[x["profile_id"] for x in z],
   "positive_class_count":sum(x["R"] is not None and x["R"]>0 for x in rows if x["word"]==w)}
 total_weighted=sum(x["multiplicity"] for x in rows if x["R"] is not None and x["R"]>0 and x["distance_bits"]<=threshold)
 total_class=sum(1 for x in rows if x["R"] is not None and x["R"]>0 and x["distance_bits"]<=threshold)
 ranked_weighted=sorted(words,key=lambda w:(-out[w]["component_weighted_count"],w))
 ranked_class=sorted(words,key=lambda w:(-out[w]["class_deduplicated_count"],w))
 return {"by_word":out,"total_near_component_cells":total_weighted,
  "total_near_class_word_pairs":total_class,
  "target_weighted_share":out[TARGET]["component_weighted_count"]/total_weighted if total_weighted else None,
  "target_class_share":out[TARGET]["class_deduplicated_count"]/total_class if total_class else None,
  "target_weighted_rank":1+sum(out[w]["component_weighted_count"]>out[TARGET]["component_weighted_count"] for w in words),
  "target_class_rank":1+sum(out[w]["class_deduplicated_count"]>out[TARGET]["class_deduplicated_count"] for w in words),
  "ranked_words_weighted":ranked_weighted,"ranked_words_class":ranked_class}

def analyze(ah71,ab,ah716,ah717,ah720):
 if ah720.get("status")!="validated":raise ValueError("AH.7.20 invalid")
 classes=ah727.ah718.prepare_classes(ah71,ab,ah716,ah717)
 words=ah720.get("D8_class_order")
 if not isinstance(words,list) or len(words)!=30 or TARGET not in words:raise ValueError("D8 word order invalid")
 positive=[c for c in classes if sum(map(sum,c["matrix"]))>0]
 if len(positive)!=22 or sum(c["multiplicity"] for c in positive)!=20909:raise ValueError("positive class partition mismatch")
 results={}
 for hi,h in enumerate(HOLONOMIES):
  selected,N,nw,base_rows=census(positive,words,hi)
  base=metrics(base_rows,words)
  loo=[]
  for omitted in sorted(positive,key=lambda c:c["profile_id"]):
   rem,Nr,nwr,rows=census(positive,words,hi,omitted["profile_id"])
   m=metrics(rows,words)
   loo.append({"omitted_profile_id":omitted["profile_id"],
    "omitted_class_label":omitted["exact_class_label"],
    "omitted_multiplicity":omitted["multiplicity"],
    "remaining_class_count":len(rem),
    "remaining_component_count":sum(c["multiplicity"] for c in rem),
    "remaining_total_mass":Nr,
    "target_R_after_recalculation":next(x["R"] for x in rows if x["word"]==TARGET and x["profile_id"]=="P25") if any(x["word"]==TARGET and x["profile_id"]=="P25" for x in rows) else None,
    "target_metrics":m["by_word"][TARGET],
    "all_metrics":m,
    "near_boundary_class_cells":[{"profile_id":x["profile_id"],"word":x["word"],"multiplicity":x["multiplicity"],"R":x["R"],"distance_bits":x["distance_bits"]} for x in rows if x["R"] is not None and x["R"]>0 and x["distance_bits"]<=THRESHOLD],
    "delta_target_weighted_share":m["target_weighted_share"]-base["target_weighted_share"],
    "delta_target_class_share":m["target_class_share"]-base["target_class_share"],
    "target_weighted_rank":m["target_weighted_rank"],
    "target_class_rank":m["target_class_rank"]})
  loo_sorted=sorted(loo,key=lambda x:(-abs(x["delta_target_weighted_share"]),x["omitted_profile_id"]))
  # Inspect a short list of theoretically salient classes and the strongest perturbations.
  by_id={x["omitted_profile_id"]:x for x in loo}
  results[h]={"baseline":{"total_mass":N,"component_count":sum(c["multiplicity"] for c in positive),
    "class_count":len(positive),"metrics":base,
    "target_class_values":[x for x in base_rows if x["word"]==TARGET]},
   "leave_one_class_out":loo,
   "most_influential_by_weighted_share":loo_sorted[:8],
   "selected_class_deletions":{pid:by_id[pid] for pid in ("P25","P24","P20","P04") if pid in by_id},
   "stability_summary":{"target_rank_one_weighted_all_deletions":all(x["target_weighted_rank"]==1 for x in loo),
    "target_rank_one_deduplicated_all_deletions":all(x["target_class_rank"]==1 for x in loo),
    "min_target_weighted_share":min(x["all_metrics"]["target_weighted_share"] for x in loo),
    "max_target_weighted_share":max(x["all_metrics"]["target_weighted_share"] for x in loo),
    "min_target_class_share":min(x["all_metrics"]["target_class_share"] for x in loo),
    "max_target_class_share":max(x["all_metrics"]["target_class_share"] for x in loo),
    "deletions_with_target_count_zero_weighted":sum(x["target_metrics"]["component_weighted_count"]==0 for x in loo),
    "deletions_with_target_count_zero_class":sum(x["target_metrics"]["class_deduplicated_count"]==0 for x in loo)}}
 return {"status":"validated","stage":"AH.7.28","target_word":TARGET,
  "threshold_abs_log2_R_bits":THRESHOLD,"sources":EXPECTED,
  "method":{"deletion_unit":"one exact isomorphism class at a time","recalculation":"remove its multiplicity-weighted C8 matrix from N_h and every n_wh; recompute each remaining class R using its own per-component n_ch","metrics":"both component-weighted and one-vote-per-class near-boundary counts; recompute rankings among all 30 D8 words","interpretation":"descriptive finite-census influence analysis, not inferential jackknife or uncertainty interval"},
  "positive_class_count":len(positive),"positive_component_count":sum(c["multiplicity"] for c in positive),
  "results_by_holonomy":results,
  "interpretation_limit":"Leave-one-class-out influence is sensitivity to this finite class partition; it is not a sampling-based jackknife, statistical significance, causal effect, isotopy invariant, or universality claim."}

def main():
 p=argparse.ArgumentParser()
 for n in ("ah71","ab","ah716","ah717","ah720"):p.add_argument("--"+n,type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);a=p.parse_args()
 d=analyze(*(load_json(getattr(a,n),n) for n in ("ah71","ab","ah716","ah717","ah720")))
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"results":{h:d["results_by_holonomy"][h]["stability_summary"] for h in HOLONOMIES},
  "selected":{h:{pid:{"share":x["all_metrics"]["target_weighted_share"],"dedup":x["all_metrics"]["target_class_share"],"rank":x["target_weighted_rank"]} for pid,x in d["results_by_holonomy"][h]["selected_class_deletions"].items()} for h in HOLONOMIES}},sort_keys=True))
if __name__=="__main__":main()
