#!/usr/bin/env python3
"""AH.7.36: independent provenance decomposition of selected sixth-order extremes."""
from __future__ import annotations
import argparse, hashlib, importlib.util, itertools, json, math
from pathlib import Path
import mpmath as mp

HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah735",HERE/"analyze_stage583cz3ah7_35_sixth_order_class_interactions.py")
ah735=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah735)
base=ah735.a
EXPECTED_AH35="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"

def load_ah35(path):
 raw=path.read_bytes()
 digest=hashlib.sha256(raw).hexdigest()
 if digest!=EXPECTED_AH35: raise ValueError(f"AH.7.35 JSON SHA-256 mismatch: {digest}")
 d=json.loads(raw)
 if d.get("status")!="validated" or d.get("stage")!="AH.7.35": raise ValueError("AH.7.35 artifact invalid")
 return d,digest

def log2_ratio(n,N,wm,cm,precision):
 if min(n,N,wm,cm)<=0: return None
 def exact_count(value):
  if isinstance(value,float):
   if not value.is_integer(): raise ValueError(f"non-integral count in source: {value!r}")
   value=int(value)
  return mp.mpf(str(value))
 with mp.workdps(precision):
  x=exact_count(n)*exact_count(N)/(exact_count(wm)*exact_count(cm))
  return mp.log(x)/mp.log(2)

def state_values(positive,words,hi,excluded,precision):
 excluded=set(excluded); selected=[c for c in positive if c["profile_id"] not in excluded]
 N=sum(c["multiplicity"]*sum(row[hi] for row in c["matrix"]) for c in selected)
 nw=[sum(c["multiplicity"]*c["matrix"][wi][hi] for c in selected) for wi in range(len(words))]
 vals={}
 for c in selected:
  cm=sum(row[hi] for row in c["matrix"])
  for wi,w in enumerate(words):
   v=log2_ratio(c["matrix"][wi][hi],N,nw[wi],cm,precision)
   if v is not None: vals[(c["profile_id"],w)]=v
 return vals

def subsets_for(Q):
 return [tuple(x) for k in range(7) for x in itertools.combinations(Q,k)]

def decompose(Q,key,cache,precision):
 with mp.workdps(precision):
  rows=[]; by_order={k:mp.mpf("0") for k in range(7)}
  pos=mp.mpf("0");neg=mp.mpf("0")
  for E in subsets_for(Q):
   f=cache[E].get(key)
   if f is None: raise ValueError(f"missing finite f(E) for {E}, {key}")
   sign=(-1)**(6-len(E));term=sign*f
   by_order[len(E)]+=term
   if term>=0:pos+=term
   else:neg+=term
   rows.append({"excluded_subset":list(E),"order":len(E),"sign":sign,
    "f_log2_R_bits":mp.nstr(f,precision),"signed_term_bits":mp.nstr(term,precision)})
  total=sum(by_order.values())
  return {"terms":rows,"by_exclusion_order_signed_bits":{str(k):mp.nstr(v,precision) for k,v in by_order.items()},
   "positive_term_sum_bits":mp.nstr(pos,precision),"negative_term_sum_bits":mp.nstr(neg,precision),
   "signed_sum_bits":mp.nstr(total,precision),"absolute_sum_bits":mp.nstr(pos-neg,precision),
   "cancellation_ratio":mp.nstr(abs(total)/(pos-neg) if pos!=neg else mp.mpf(0),precision)}

def lower_order(Q,key,cache,precision):
 # Five-way finite difference on each of the six 5-class faces, using the same witness.
 with mp.workdps(precision):
  out=[]
  for removed in Q:
   face=tuple(x for x in Q if x!=removed); total=mp.mpf("0")
   for k in range(6):
    for E in itertools.combinations(face,k):
     f=cache[tuple(sorted(E))].get(key)
     if f is None: raise ValueError(f"missing fifth-order face state {E}, {key}")
     total+=((-1)**(5-k))*f
   out.append({"removed_from_sixset":removed,"five_class_face":list(face),"I5_same_cell_bits":mp.nstr(total,precision)})
  return out

def analyze(inputs,ah35,precision=80):
 if precision<50: raise ValueError("precision must be at least 50 decimal digits")
 classes=base.ah727.ah718.prepare_classes(*inputs[:4],inputs[4]) if False else base.ah727.ah718.prepare_classes(inputs[0],inputs[1],inputs[2],inputs[3])
 words=inputs[4].get("D8_class_order")
 if inputs[4].get("status")!="validated" or not isinstance(words,list) or len(words)!=30: raise ValueError("AH.7.20 input invalid")
 positive=sorted((c for c in classes if sum(map(sum,c["matrix"]))>0),key=lambda c:c["profile_id"])
 ids={c["profile_id"] for c in positive}
 if len(positive)!=22 or sum(c["multiplicity"] for c in positive)!=20909: raise ValueError("positive class partition mismatch")
 mainQ=("P04","P05","P11","P18","P20","P24")
 if not set(mainQ)<=ids: raise ValueError("dominant sextuple absent")
 selected_by_h={}; q_union={mainQ}
 for h in base.HOLONOMIES:
  v=ah35["results_by_holonomy"][h]
  chosen=v["largest_sixth_order_sextuples"][:6]
  chosen=chosen+[next(x for x in v["largest_crossing_sextuples"] if x["excluded_classes"]==v["summary"]["max_crossing_sextuple"])]
  selected_by_h[h]=chosen
  q_union.update(tuple(x["excluded_classes"]) for x in chosen)
 results={}
 for hi,h in enumerate(base.HOLONOMIES):
  # Only the union of subsets needed for selected Qs is recomputed; no sampling.
  needed={tuple(sorted(E)) for Q in q_union for E in subsets_for(Q)}
  cache={E:state_values(positive,words,hi,E,precision) for E in sorted(needed,key=lambda z:(len(z),z))}
  chosen_map={tuple(x["excluded_classes"]):x for x in selected_by_h[h]}
  per_q=[]
  qlist=[mainQ]+[tuple(x["excluded_classes"]) for x in selected_by_h[h] if tuple(x["excluded_classes"])!=mainQ]
  seen=set()
  for Q in qlist:
   if Q in seen: continue
   seen.add(Q)
   src=chosen_map.get(Q)
   witness=src["max_interaction_cell"] if src else {"retained_class":"P13","word":base.TARGET}
   key=(witness["retained_class"],witness["word"])
   if key[0] in Q: raise ValueError("witness class is excluded")
   dec=decompose(Q,key,cache,precision)
   dec["five_order_faces_same_witness"]=lower_order(Q,key,cache,precision)
   dec["excluded_classes"]=list(Q);dec["witness"]={"retained_class":key[0],"word":key[1]}
   dec["source_ah735_max_abs_bits"]=src["max_abs_sixth_order_bits"] if src else None
   per_q.append(dec)
  # Explicit main witness in both holonomies, regardless of a top list's witness.
  main=next(x for x in per_q if tuple(x["excluded_classes"])==mainQ)
  if main["witness"]!={"retained_class":"P13","word":base.TARGET}:
   main_explicit=decompose(mainQ,("P13",base.TARGET),cache,precision)
   main_explicit["five_order_faces_same_witness"]=lower_order(mainQ,("P13",base.TARGET),cache,precision)
   main_explicit["excluded_classes"]=list(mainQ);main_explicit["witness"]={"retained_class":"P13","word":base.TARGET}
   main_explicit["source_ah735_max_abs_bits"]=ah35["results_by_holonomy"][h]["summary"]["max_abs_sixth_order_bits"]
   main=main_explicit
  results[h]={"dominant_sextuple_P13_11111111":main,"selected_extreme_sextuples":per_q,
   "recomputed_subset_states":len(cache),"precision_decimal_digits":precision}
 return {"status":"validated","stage":"AH.7.36","source_ah35_sha256":EXPECTED_AH35,
  "method":"Independent recomputation of every required subset state for the dominant sextuple and selected top-residual/crossing sextuples. For each witness, all 64 f(E)=log2 R values are recomputed from integer marginals and summed at arbitrary precision. Five-way face differences are separately reported as sensitivity diagnostics.",
  "precision":"mpmath arbitrary precision logarithms from exact integer ratios; no rounded AH.7.35 f-values reused.",
  "precision_decimal_digits":precision,"subset_state_cache_scope":"union of all 64-subset lattices required by the selected sextuples only; no sampling within those lattices.",
  "interpretation_limit":"Finite deterministic functional decomposition, not a topological invariant, causal explanation, inferential significance, or universality result.",
  "results_by_holonomy":results}

def main():
 p=argparse.ArgumentParser()
 for n in ("ah71","ab","ah716","ah717","ah720"):p.add_argument("--"+n,type=Path,required=True)
 p.add_argument("--ah35",type=Path,required=True);p.add_argument("--output",type=Path,required=True)
 p.add_argument("--precision",type=int,default=80);v=p.parse_args()
 d35,digest=load_ah35(v.ah35)
 src=[base.load_json(getattr(v,n),n) for n in ("ah71","ab","ah716","ah717","ah720")]
 d=analyze(src,d35,v.precision)
 v.output.parent.mkdir(parents=True,exist_ok=True)
 v.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"precision":d["precision_decimal_digits"],
  "main":{h:d["results_by_holonomy"][h]["dominant_sextuple_P13_11111111"]["signed_sum_bits"] for h in base.HOLONOMIES}},sort_keys=True))
if __name__=="__main__":main()
