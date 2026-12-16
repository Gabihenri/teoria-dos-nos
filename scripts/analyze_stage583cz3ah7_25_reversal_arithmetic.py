#!/usr/bin/env python3
"""AH.7.25: arithmetic factorization of the four AH.7.24 sign reversals."""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, math
from pathlib import Path

EXPECTED={
 "ah71":"42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87",
 "ab":"52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1",
 "ah716":"b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206",
 "ah717":"68f84e025d509e949ad634f284c957a9df1582a618883943cc26c7fe37a3801c",
 "ah724":"91c003ad665e701a807944cc6d5187df62f2e82d3eb59d6635424b7268530ed4",
}
HOLONOMIES=("{1,4}","{2,3}")
EXPECTED_REVERSALS={
 (545423,"00101101"):"->+",
 (545423,"01101111"):"->+",
 (82674,"00010111"):"+>-",
 (332438,"00001001"):"->+",
}
HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah718",HERE/"analyze_stage583cz3ah7_18_exact_class_kl_contributions.py")
ah718=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah718)

def load_json(path,key):
 raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
 if digest!=EXPECTED[key]:raise ValueError(f"{key} SHA-256 mismatch: {digest}")
 return json.loads(raw)

def sign(x,eps=1e-15):
 if not math.isfinite(float(x)):raise ValueError("nonfinite value")
 return "0" if abs(float(x))<=eps else ("+" if x>0 else "-")

def log2ratio(a,b):
 if a<=0 or b<=0:raise ValueError("log ratio requires positive counts")
 return math.log2(a/b)

def analyze(ah71,ab,ah716,ah717,ah724):
 if ah724.get("status")!="validated" or ah724.get("stage")!="AH.7.24":raise ValueError("AH.7.24 reference invalid")
 classes=ah718.prepare_classes(ah71,ab,ah716,ah717)
 by_root={}
 for c in classes:
  mat=c["matrix"]
  if sum(map(sum,mat))==0:continue
  for root in c["roots"]:by_root[int(root)]={"profile_id":c["profile_id"],"class_label":c["exact_class_label"],"matrix":mat}
 roots=list(by_root)
 if len(roots)!=20909:raise ValueError("component census mismatch")
 totals={};rows={};cols={}
 for hi,h in enumerate(HOLONOMIES):
  totals[h]=sum(by_root[r]["matrix"][w][hi] for r in roots for w in range(30))
  rows[h]=[sum(by_root[r]["matrix"][w][hi] for r in roots) for w in range(30)]
  cols[h]={r:sum(by_root[r]["matrix"][w][hi] for w in range(30)) for r in roots}
 words=ah724["global"]["D8_word_transition_counts"]
 # Recover canonical word order from the 30-element map, and use exact target words.
 if len(words)!=30:raise ValueError("AH.7.24 D8 word map invalid")
 results=[]
 for (root,word),expected_transition in EXPECTED_REVERSALS.items():
  meta=by_root[root]
  if meta["class_label"] not in ("CU-singleton-profile-P04","CU-singleton-profile-P13","CU-singleton-profile-P20"):
   raise ValueError("reversal component is not in expected singleton class")
  # Matrix order follows AH.7.20 D8_class_order, stored in AH.7.24 class audit.
  # Find the word index by its key in the transition map; insertion order is preserved by JSON.
  word_order=list(words.keys())
  wi=word_order.index(word)
  factors={}
  for hi,h in enumerate(HOLONOMIES):
   n=meta["matrix"][wi][hi];N=totals[h];nw=rows[h][wi];nc=cols[h][root]
   if min(n,N,nw,nc)<=0:raise ValueError(f"zero marginal in reversal cell {root}/{word}/{h}")
   ratio=(n*N)/(nw*nc)
   logratio=math.log2(ratio)
   term=(n/N)*logratio
   factors[h]={"n_joint":n,"N_total":N,"n_word":nw,"n_component":nc,
    "ratio_R":ratio,"log2_R_bits":logratio,"weight_n_over_N":n/N,"signed_KL_term_bits":term,
    "sign":sign(term)}
  a=factors[HOLONOMIES[0]];b=factors[HOLONOMIES[1]]
  transition=f'{a["sign"]}>{b["sign"]}'
  if transition!=expected_transition:raise ValueError(f"transition mismatch {root}/{word}: {transition}")
  delta={
   "joint_count_factor_log2":log2ratio(a["n_joint"],b["n_joint"]),
   "total_mass_factor_log2":log2ratio(a["N_total"],b["N_total"]),
   "word_marginal_factor_log2":-log2ratio(a["n_word"],b["n_word"]),
   "component_marginal_factor_log2":-log2ratio(a["n_component"],b["n_component"])}
  delta["sum_log2_ratio_change_bits"]=sum(delta.values())
  delta["direct_log2_ratio_change_bits"]=a["log2_R_bits"]-b["log2_R_bits"]
  if abs(delta["sum_log2_ratio_change_bits"]-delta["direct_log2_ratio_change_bits"])>1e-12:
   raise ValueError("log-ratio factorization failed")
  results.append({"component_root":root,"profile_id":meta["profile_id"],"word":word,
   "transition":transition,"by_holonomy":factors,"factorization_H14_minus_H23":delta,
   "ratio_crosses_unity":a["ratio_R"]<1<b["ratio_R"] or b["ratio_R"]<1<a["ratio_R"]})
 # Compare computed KL terms with AH.7.24 reversal record.
 ref={(int(x["component_root"]),x["word"]):x for x in ah724["global"]["reversals"]}
 for x in results:
  rr=ref[(x["component_root"],x["word"])]
  for h,key in zip(HOLONOMIES,("H_1_4_bits","H_2_3_bits")):
   if abs(x["by_holonomy"][h]["signed_KL_term_bits"]-rr[key])>1e-12:
    raise ValueError("AH.7.24 signed contribution reconciliation failed")
 return {"status":"validated","stage":"AH.7.25",
  "sources":{"AH.7.1":EXPECTED["ah71"],"583-AB":EXPECTED["ab"],"AH.7.16":EXPECTED["ah716"],"AH.7.17":EXPECTED["ah717"],"AH.7.24":EXPECTED["ah724"]},
  "formula":"sign(k)=sign(log2 R), R=n_joint*N_total/(n_word*n_component), since n_joint/N_total>0. Delta log2 R = log2(n_joint14/n_joint23)+log2(N14/N23)-log2(n_word14/n_word23)-log2(n_component14/n_component23).",
  "component_count":len(roots),"reversal_count":len(results),"reversals":results,
  "interpretation_limit":"Exact arithmetic decomposition for the four previously identified cells in this finite weighted census. It does not establish causal or topological interpretation, significance, or universality."}

def main():
 p=argparse.ArgumentParser()
 for n in ("ah71","ab","ah716","ah717","ah724"):p.add_argument("--"+n,type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);a=p.parse_args()
 d=analyze(*(load_json(getattr(a,n),n) for n in ("ah71","ab","ah716","ah717","ah724")))
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"reversals":[{"root":x["component_root"],"word":x["word"],"transition":x["transition"],"R14":x["by_holonomy"][HOLONOMIES[0]]["ratio_R"],"R23":x["by_holonomy"][HOLONOMIES[1]]["ratio_R"],"factorization":x["factorization_H14_minus_H23"]} for x in d["reversals"]]},sort_keys=True))
if __name__=="__main__":main()
