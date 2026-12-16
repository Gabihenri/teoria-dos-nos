#!/usr/bin/env python3
"""AH.7.27: test whether D8 word 11111111 concentrates near-boundary enrichment."""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, math
from collections import Counter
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
THRESHOLDS=(0.01,0.05,0.1,0.25,0.5,1.0)
HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah718",HERE/"analyze_stage583cz3ah7_18_exact_class_kl_contributions.py")
ah718=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah718)

def load_json(path,key):
 raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
 if digest!=EXPECTED[key]:raise ValueError(f"{key} SHA-256 mismatch: {digest}")
 return json.loads(raw)

def summarize(records):
 positive=[x["R"] for x in records if x["R"] is not None and x["R"]>0]
 distances=sorted(abs(math.log2(x)) for x in positive)
 return {
  "cells":len(records),"positive_R":len(positive),
  "zero_R":sum(x["R"]==0 for x in records if x["R"] is not None),
  "undefined_R":sum(x["R"] is None for x in records),
  "below_unity":sum(x<1 for x in positive),"above_unity":sum(x>1 for x in positive),
  "near_unity":{str(t):sum(d<=t for d in distances) for t in THRESHOLDS},
  "median_abs_log2_R_bits":distances[len(distances)//2] if distances else None,
  "min_abs_log2_R_bits":distances[0] if distances else None,
 }

def analyze(ah71,ab,ah716,ah717,ah720):
 if ah720.get("status")!="validated":raise ValueError("AH.7.20 invalid")
 classes=ah718.prepare_classes(ah71,ab,ah716,ah717)
 words=ah720.get("D8_class_order")
 if not isinstance(words,list) or len(words)!=30 or TARGET not in words:raise ValueError("invalid D8 word order")
 components=[(int(root),c["profile_id"],c["exact_class_label"],c["matrix"])
  for c in classes if sum(map(sum,c["matrix"]))>0 for root in c["roots"]]
 if len(components)!=20909:raise ValueError("component census mismatch")
 wi_target=words.index(TARGET)
 results={}
 for hi,h in enumerate(HOLONOMIES):
  N=sum(m[w][hi] for _,_,_,m in components for w in range(30))
  nw=[sum(m[w][hi] for _,_,_,m in components) for w in range(30)]
  nc={root:sum(m[w][hi] for w in range(30)) for root,_,_,m in components}
  class_members={}
  for c in classes:
   if sum(map(sum,c["matrix"]))>0:
    class_members[c["profile_id"]]=c
  all_by_word={w:[] for w in words}
  class_by_word={w:[] for w in words}
  target_decomp=[]
  for root,pid,label,m in components:
   for j,word in enumerate(words):
    n=m[j][hi];cm=nc[root];wm=nw[j]
    R=None if wm==0 or cm==0 else (n*N)/(wm*cm)
    rec={"root":root,"profile_id":pid,"word":word,"R":R}
    all_by_word[word].append(rec)
    if word==TARGET:target_decomp.append({"root":root,"profile_id":pid,"class_label":label,"n_joint":n,"N_total":N,"n_word":wm,"n_component":cm,"R":R})
  for pid,c in sorted(class_members.items()):
   m=c["matrix"];cm=sum(row[hi] for row in m)
   for j,word in enumerate(words):
    wm=nw[j];n=m[j][hi]
    R=None if wm==0 or cm==0 else (n*N)/(wm*cm)
    class_by_word[word].append({"profile_id":pid,"multiplicity":c["multiplicity"],"n_joint":n,"n_word":wm,"n_component":cm,"R":R,"within_component_word_share":n/cm if cm else None,"global_word_share":wm/N if N else None,"log2_R_bits":math.log2(R) if R and R>0 else None})
  word_stats={}
  for word in words:
   word_stats[word]={
    "component_weighted":summarize(all_by_word[word]),
    "one_vote_per_exact_class":summarize(class_by_word[word]),
    "class_count":len(class_by_word[word]),
    "positive_classes":sum(x["R"] is not None and x["R"]>0 for x in class_by_word[word]),
    "near_unity_class_counts":{str(t):sum(x["R"] is not None and x["R"]>0 and abs(math.log2(x["R"]))<=t for x in class_by_word[word]) for t in THRESHOLDS},
   }
  # Target word's exact arithmetic decomposition of log2 R.
  decomposition=[]
  for x in target_decomp:
   if x["R"] is None or x["R"]<=0:continue
   n,Nv,wm,cm=x["n_joint"],x["N_total"],x["n_word"],x["n_component"]
   terms={"joint_count":math.log2(n),"global_mass":math.log2(Nv),"word_marginal":-math.log2(wm),"component_marginal":-math.log2(cm)}
   decomposition.append({"root":x["root"],"profile_id":x["profile_id"],"R":x["R"],
    "log2_R_bits":math.log2(x["R"]),"terms_bits":terms,"sum_terms_bits":sum(terms.values())})
  target_records=all_by_word[TARGET]
  target_unique=class_by_word[TARGET]
  target_positive=[x for x in target_records if x["R"] is not None and x["R"]>0]
  target_near={str(t):sum(abs(math.log2(x["R"]))<=t for x in target_positive) for t in THRESHOLDS}
  total_near={str(t):sum(x["component_weighted"]["near_unity"][str(t)] for x in word_stats.values()) for t in THRESHOLDS}
  target_class_near={str(t):sum(x["R"] is not None and x["R"]>0 and abs(math.log2(x["R"]))<=t for x in target_unique) for t in THRESHOLDS}
  # Weighted concentration is also decomposed by class, exposing multiplicity.
  class_target=[]
  for x in target_unique:
   if x["R"] is not None and x["R"]>0:
    class_target.append({**x,"abs_log2_R_bits":abs(math.log2(x["R"]))})
  class_target.sort(key=lambda x:x["abs_log2_R_bits"])
  # Validate that class multiplicities reconstruct component counts and all same-class ratios.
  if sum(c["multiplicity"] for c in class_members.values())!=len(components):raise ValueError("class multiplicities fail to reconstruct components")
  for word in words:
   for x in class_by_word[word]:
    vals=[z["R"] for z in all_by_word[word] if z["profile_id"]==x["profile_id"]]
    defined=[v for v in vals if v is not None]
    if defined and any(abs(v-x["R"])>1e-12 for v in defined):raise ValueError("within-class ratio nonuniformity")
  results[h]={
   "total_mass":N,"positive_component_count":sum(v>0 for v in nc.values()),
   "word_marginal_positive_words":sum(v>0 for v in nw),
   "target_word":{"word":TARGET,"component_weighted":summarize(target_records),
    "one_vote_per_exact_class":summarize(target_unique),
    "near_unity_counts_weighted":target_near,"near_unity_counts_class_deduplicated":target_class_near,
    "share_of_all_near_unity_component_cells":{str(t):target_near[str(t)]/total_near[str(t)] if total_near[str(t)] else None for t in THRESHOLDS},
    "share_of_all_near_unity_class_word_pairs":{str(t):target_class_near[str(t)]/sum(x["one_vote_per_exact_class"]["near_unity"][str(t)] for x in word_stats.values()) if sum(x["one_vote_per_exact_class"]["near_unity"][str(t)] for x in word_stats.values()) else None for t in THRESHOLDS},
    "top_nearest_classes":class_target[:15],
    "all_exact_class_cells_for_target_word":class_by_word[TARGET],
    "multiplicity_weighted_near_unity_class_contributions":{str(t):[{"profile_id":x["profile_id"],"multiplicity":x["multiplicity"],"R":x["R"],"abs_log2_R_bits":abs(x["log2_R_bits"])} for x in class_by_word[TARGET] if x["R"] is not None and x["R"]>0 and abs(math.log2(x["R"]))<=t] for t in THRESHOLDS},
    "log_ratio_decomposition":decomposition},
   "all_words":word_stats,
   "target_word_rank_by_near_0_1_component_cells":1+sum(v["component_weighted"]["near_unity"]["0.1"]>target_near["0.1"] for v in word_stats.values()),
   "target_word_rank_by_near_0_1_class_pairs":1+sum(v["one_vote_per_exact_class"]["near_unity"]["0.1"]>target_class_near["0.1"] for v in word_stats.values()),
  }
 return {"status":"validated","stage":"AH.7.27","target_word":TARGET,
  "sources":EXPECTED,"component_count":len(components),"exact_class_count_positive_C8":len([c for c in classes if sum(map(sum,c["matrix"]))>0]),
  "method":{"R":"n_joint*N_total/(n_word*n_component)","distance":"abs(log2(R))","multiplicity_control":"compare all component cells with one vote per exact isomorphism class; AH.7.17 validates identical C8 matrices within each class",
   "log_decomposition":"log2 R = log2 n_joint + log2 N_total - log2 n_word - log2 n_component"},
  "results_by_holonomy":results,
  "interpretation_limit":"Finite descriptive census; no causal, statistical-significance, isotopy-invariance, or universality claim."}

def main():
 p=argparse.ArgumentParser()
 for n in ("ah71","ab","ah716","ah717","ah720"):p.add_argument("--"+n,type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);a=p.parse_args()
 d=analyze(*(load_json(getattr(a,n),n) for n in ("ah71","ab","ah716","ah717","ah720")))
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"target_word":d["target_word"],"results":{h:{"target":d["results_by_holonomy"][h]["target_word"]["near_unity_counts_weighted"],"dedup":d["results_by_holonomy"][h]["target_word"]["near_unity_counts_class_deduplicated"],"share":d["results_by_holonomy"][h]["target_word"]["share_of_all_near_unity_component_cells"]} for h in HOLONOMIES}},sort_keys=True))
if __name__=="__main__":main()
