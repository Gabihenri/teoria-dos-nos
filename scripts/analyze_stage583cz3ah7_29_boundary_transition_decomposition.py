#!/usr/bin/env python3
"""AH.7.29: exact decomposition of near-boundary transitions after class deletion."""
from __future__ import annotations
import argparse, collections, importlib.util, json, math
from pathlib import Path
HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah728",HERE/"analyze_stage583cz3ah7_28_leave_one_class_out.py")
ah728=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah728)
T=ah728.THRESHOLD
HOLONOMIES=ah728.HOLONOMIES
TARGET=ah728.TARGET

def near(r):
 return r["R"] is not None and r["R"]>0 and r["distance_bits"]<=T

def decompose(before,after,N0,N1,nw0,nw1,word_index):
 if before["R"] is None or before["R"]<=0 or after["R"] is None or after["R"]<=0:
  raise ValueError("transition decomposition requires positive finite ratios on both sides")
 total_term=math.log2(N1/N0)
 word_term=-math.log2(nw1[word_index]/nw0[word_index])
 delta=math.log2(after["R"])-math.log2(before["R"])
 if abs(delta-(total_term+word_term))>1e-10:
  raise AssertionError("log-ratio decomposition failed")
 return {"delta_log2_R":delta,"global_total_term_bits":total_term,
  "global_word_marginal_term_bits":word_term,
  "word_term_abs_share":abs(word_term)/(abs(word_term)+abs(total_term)) if abs(word_term)+abs(total_term) else 0.0,
  "N_ratio":N1/N0,"word_marginal_ratio":nw1[word_index]/nw0[word_index]}

def analyze(ah71,ab,ah716,ah717,ah720):
 classes=ah728.ah727.ah718.prepare_classes(ah71,ab,ah716,ah717)
 words=ah720["D8_class_order"]
 positive=[c for c in classes if sum(map(sum,c["matrix"]))>0]
 if len(positive)!=22 or sum(c["multiplicity"] for c in positive)!=20909 or len(words)!=30:
  raise ValueError("AH.7.29 source partition mismatch")
 out={}
 for hi,h in enumerate(HOLONOMIES):
  _,N0,nw0,base_rows=ah728.census(positive,words,hi)
  base={(r["profile_id"],r["word"]):r for r in base_rows}
  baseline_near={k for k,r in base.items() if near(r)}
  transitions=[]; per_class=[]; word_counts=collections.Counter()
  for omitted in sorted(positive,key=lambda c:c["profile_id"]):
   remaining,N1,nw1,rows=ah728.census(positive,words,hi,omitted["profile_id"])
   current={(r["profile_id"],r["word"]):r for r in rows}
   entered=[]; exited=[]
   for key,after in current.items():
    before=base[key]; was=key in baseline_near; now=near(after)
    if was==now: continue
    kind="enter" if now else "exit"
    dec=decompose(before,after,N0,N1,nw0,nw1,words.index(key[1]))
    item={"omitted_class":omitted["profile_id"],"class":key[0],"word":key[1],
      "transition":kind,"baseline_R":before["R"],"new_R":after["R"],
      "baseline_distance_bits":before["distance_bits"],"new_distance_bits":after["distance_bits"],**dec}
    (entered if now else exited).append(item);transitions.append(item);word_counts[(key[1],kind)]+=1
   per_class.append({"omitted_class":omitted["profile_id"],"multiplicity":omitted["multiplicity"],
     "entered_count":len(entered),"exited_count":len(exited),"entered":entered,"exited":exited,
     "N_ratio":N1/N0})
  by_word={}
  for w in words:
   z=[x for x in transitions if x["word"]==w]
   by_word[w]={"entered":sum(x["transition"]=="enter" for x in z),
     "exited":sum(x["transition"]=="exit" for x in z)}
  target=[x for x in transitions if x["word"]==TARGET]
  summary={"baseline_near_class_word_cells":len(baseline_near),
   "transition_events":len(transitions),
   "entered_events":sum(x["transition"]=="enter" for x in transitions),
   "exited_events":sum(x["transition"]=="exit" for x in transitions),
   "target_entered_events":sum(x["transition"]=="enter" for x in target),
   "target_exited_events":sum(x["transition"]=="exit" for x in target),
   "word_marginal_dominant_events":sum(x["word_term_abs_share"]>0.5 for x in transitions),
   "global_total_dominant_events":sum(x["word_term_abs_share"]<0.5 for x in transitions),
   "word_marginal_and_total_equal_events":sum(abs(x["word_term_abs_share"]-.5)<1e-12 for x in transitions),
   "median_word_term_abs_share":sorted(x["word_term_abs_share"] for x in transitions)[len(transitions)//2] if transitions else None,
   "top_words_by_transition":sorted([{"word":w,**v} for w,v in by_word.items() if v["entered"]+v["exited"]],key=lambda x:(-(x["entered"]+x["exited"]),x["word"]))}
  out[h]={"baseline":{"N":N0,"n_word":{w:nw0[i] for i,w in enumerate(words)},
     "near_cells":sorted([{"class":c,"word":w,"R":base[(c,w)]["R"],"distance_bits":base[(c,w)]["distance_bits"]} for c,w in baseline_near],key=lambda x:(x["word"],x["class"]))},
    "summary":summary,"transitions":transitions,"by_omitted_class":per_class}
 return {"status":"validated","stage":"AH.7.29","threshold_abs_log2_R_bits":T,
  "target_word":TARGET,"source_hashes":ah728.EXPECTED,
  "identity":"Delta log2 R = log2(N_after/N_before) - log2(n_word_after/n_word_before); n_joint and n_component are unchanged for each retained class.",
  "interpretation_limit":"Finite descriptive sensitivity decomposition; no causal, inferential, isotopy-invariance, or universality claim.",
  "results_by_holonomy":out}

def main():
 p=argparse.ArgumentParser()
 for n in ("ah71","ab","ah716","ah717","ah720"):p.add_argument("--"+n,type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);a=p.parse_args()
 data={n:ah728.load_json(getattr(a,n),n) for n in ("ah71","ab","ah716","ah717","ah720")}
 d=analyze(**data);a.output.parent.mkdir(parents=True,exist_ok=True)
 a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({h:d["results_by_holonomy"][h]["summary"] for h in HOLONOMIES},sort_keys=True))
if __name__=="__main__":main()
