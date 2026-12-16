#!/usr/bin/env python3
"""AH.7.26: full-census distribution of component-word enrichment ratios."""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, math, statistics
from collections import Counter
from pathlib import Path

EXPECTED={
 "ah71":"42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87",
 "ab":"52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1",
 "ah716":"b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206",
 "ah717":"68f84e025d509e949ad634f284c957a9df1582a618883943cc26c7fe37a3801c",
 "ah720":"22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8",
 "ah724":"91c003ad665e701a807944cc6d5187df62f2e82d3eb59d6635424b7268530ed4",
 "ah725":"733160e6143afc071f5a3a9f36d6945543d869afc7a4ca69f828ee3759eb70ee",
}
HOLONOMIES=("{1,4}","{2,3}")
THRESHOLDS=(0.01,0.05,0.1,0.25,0.5,1.0)
HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("ah718",HERE/"analyze_stage583cz3ah7_18_exact_class_kl_contributions.py")
ah718=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(ah718)

def load_json(path,key):
 raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
 if digest!=EXPECTED[key]:raise ValueError(f"{key} SHA-256 mismatch: {digest}")
 return json.loads(raw)

def quantile(sorted_values,p):
 if not sorted_values:return None
 if len(sorted_values)==1:return float(sorted_values[0])
 pos=(len(sorted_values)-1)*p;lo=math.floor(pos);hi=math.ceil(pos)
 return float(sorted_values[lo]+(sorted_values[hi]-sorted_values[lo])*(pos-lo))

def summarize(values,zero_count,undefined_count,total_cells):
 # values contains only strictly positive R; zero joint cells are tracked separately.
 logs=sorted(math.log2(x) for x in values)
 distances=sorted(abs(x) for x in logs)
 n=len(values)
 near={}
 for t in THRESHOLDS:
  count=sum(d<=t for d in distances)
  near[str(t)]={"count":count,"fraction_of_positive_R_cells":count/n if n else None}
 return {
  "total_component_word_cells":total_cells,
  "positive_joint_and_defined_R_cells":n,
  "zero_joint_and_defined_R_cells":zero_count,
  "undefined_marginal_cells":undefined_count,
  "positive_R_quantiles":{
   "R":{str(p):quantile(sorted(values),p) for p in (0,.01,.05,.25,.5,.75,.95,.99,1)},
   "log2_R_bits":{str(p):quantile(logs,p) for p in (0,.01,.05,.25,.5,.75,.95,.99,1)},
   "absolute_log2_R_bits":{str(p):quantile(distances,p) for p in (0,.01,.05,.25,.5,.75,.95,.99,1)}},
  "positive_R_below_unity":sum(x<1 for x in values),
  "positive_R_exactly_unity":sum(x==1 for x in values),
  "positive_R_above_unity":sum(x>1 for x in values),
  "near_unity":near,
  "closest_positive_R_to_unity":min(values,key=lambda x:abs(math.log2(x))) if values else None,
  "minimum_absolute_log2_R_bits":min(distances) if distances else None,
  "maximum_absolute_log2_R_bits":max(distances) if distances else None,
 }

def analyze(ah71,ab,ah716,ah717,ah720,ah724,ah725):
 if ah720.get("status")!="validated" or ah724.get("status")!="validated" or ah725.get("status")!="validated":
  raise ValueError("upstream audit status invalid")
 if ah724.get("stage")!="AH.7.24" or ah725.get("stage")!="AH.7.25":
  raise ValueError("upstream stage identity mismatch")
 classes=ah718.prepare_classes(ah71,ab,ah716,ah717)
 components=[(int(root),c["profile_id"],c["exact_class_label"],c["matrix"])
  for c in classes if sum(map(sum,c["matrix"]))>0 for root in c["roots"]]
 if len(components)!=20909:raise ValueError(f"expected 20,909 components, got {len(components)}")
 words=ah720.get("D8_class_order")
 if not isinstance(words,list) or len(words)!=30 or len(set(words))!=30:
  raise ValueError("invalid canonical D8 word order")
 totals={};word_totals={};component_totals={}
 for hi,h in enumerate(HOLONOMIES):
  totals[h]=sum(m[w][hi] for _,_,_,m in components for w in range(30))
  word_totals[h]=[sum(m[w][hi] for _,_,_,m in components) for w in range(30)]
  component_totals[h]={root:sum(m[w][hi] for w in range(30)) for root,_,_,m in components}
  if totals[h]<=0:raise ValueError("empty holonomy stratum")
 results={}
 cell_records={}
 for hi,h in enumerate(HOLONOMIES):
  positives=[];zero_count=undefined=0
  nearest_cells=[]
  class_values={}
  class_zero=Counter();class_undefined=Counter();class_cells=Counter()
  word_values={w:[] for w in words}
  word_zero=Counter();word_undefined=Counter()
  component_values=[]
  for root,pid,label,m in components:
   nc=component_totals[h][root]
   for wi,word in enumerate(words):
    nw=word_totals[h][wi];n=m[wi][hi]
    if nw<=0 or nc<=0:
     undefined+=1;word_undefined[word]+=1;class_undefined[pid]+=1;class_cells[pid]+=1
     continue
    if n==0:
     zero_count+=1;word_zero[word]+=1;class_zero[pid]+=1;class_cells[pid]+=1
     continue
    R=(n*totals[h])/(nw*nc)
    if not math.isfinite(R) or R<=0:raise ValueError("invalid positive enrichment ratio")
    positives.append(R);word_values[word].append(R);component_values.append(R)
    class_values.setdefault(pid,[]).append(R);class_cells[pid]+=1
    nearest_cells.append((abs(math.log2(R)),root,pid,label,word,R))
  total_cells=len(components)*len(words)
  summary=summarize(positives,zero_count,undefined,total_cells)
  summary["total_mass"]=totals[h]
  summary["word_marginal_zero_words"]=[words[i] for i,v in enumerate(word_totals[h]) if v==0]
  summary["components_with_zero_holonomy_mass"]=sum(v==0 for v in component_totals[h].values())
  unique_class_word={}
  for distance,root,pid,label,word,R in nearest_cells:
   key=(pid,word)
   old=unique_class_word.get(key)
   if old is None or distance<old[0]:unique_class_word[key]=(distance,root,pid,label,word,R)
  unique_sorted=sorted(unique_class_word.values())
  summary["unique_class_word_cells"] = len(unique_sorted)
  summary["unique_class_word_near_unity_counts"]={str(t):sum(item[0]<=t for item in unique_sorted) for t in THRESHOLDS}
  summary["closest_unique_class_word_cells"]=[{"component_root":root,"profile_id":pid,"class_label":label,"word":word,"R":R,"absolute_log2_distance_bits":distance} for distance,root,pid,label,word,R in unique_sorted[:50]]
  summary["per_word"]={word:summarize(vals,word_zero[word],word_undefined[word],len(components)) for word,vals in word_values.items()}
  summary["per_exact_class"]={pid:summarize(class_values.get(pid,[]),class_zero[pid],class_undefined[pid],class_cells[pid]) for pid in sorted(set(class_values)|set(class_zero)|set(class_undefined))}
  results[h]=summary
  cell_records[h]={"positive_values":positives,"word_values":word_values}
 # Explicitly locate the four AH.7.24 reversal cells in this full census.
 reversal_lookup={(int(x["component_root"]),x["word"]):x for x in ah724["global"]["reversals"]}
 ref725={(int(x["component_root"]),x["word"]):x for x in ah725["reversals"]}
 if set(reversal_lookup)!=set(ref725):raise ValueError("AH.7.24 and AH.7.25 reversal cell sets differ")
 reversals=[]
 for (root,word),record in sorted(reversal_lookup.items()):
  component=next((x for x in components if x[0]==root),None)
  if component is None:raise ValueError(f"AH.7.24 reversal root missing: {root}")
  wi=words.index(word);m=component[3];row={}
  for hi,h in enumerate(HOLONOMIES):
   n=m[wi][hi];N=totals[h];nw=word_totals[h][wi];nc=component_totals[h][root]
   if min(n,N,nw,nc)<=0:raise ValueError("reversal cell has zero marginal")
   R=n*N/(nw*nc)
   row[h]={"R":R,"log2_R_bits":math.log2(R)}
  if not (row[HOLONOMIES[0]]["R"]<1<row[HOLONOMIES[1]]["R"] or row[HOLONOMIES[1]]["R"]<1<row[HOLONOMIES[0]]["R"]):
   raise ValueError("AH.7.24 reversal does not cross R=1")
  for h in HOLONOMIES:
   if abs(row[h]["R"]-ref725[(root,word)]["by_holonomy"][h]["ratio_R"])>1e-12:
    raise ValueError("reversal ratio does not reconcile with AH.7.25")
  reversals.append({"component_root":root,"profile_id":component[1],"word":word,
   "transition":record["transition"],"by_holonomy":row})
 # Rank each reversal by its absolute log-distance to the threshold within its holonomy's positive-R census.
 for reversal in reversals:
  reversal["distance_rank_among_positive_R_cells"]={}
  for h in HOLONOMIES:
   d=abs(reversal["by_holonomy"][h]["log2_R_bits"])
   all_d=cell_records[h]["positive_values"]
   rank=1+sum(abs(math.log2(x))<d for x in all_d)
   reversal["distance_rank_among_positive_R_cells"][h]={"rank":rank,"population":len(all_d),"absolute_log2_distance_bits":d}
 return {"status":"validated","stage":"AH.7.26",
  "sources":{k:EXPECTED[k] for k in EXPECTED},
  "method":{"ratio":"R=(n_joint*N_total)/(n_word*n_component)=P(C=c|W=w,H=h)/P(C=c|H=h)",
   "scope":"all 20,909 positive-C8 components x 30 D8 words x two holonomies",
   "zero_policy":"n_joint=0 with positive marginals is recorded as R=0; zero word or component marginal makes R undefined and is counted separately",
   "near_unity_metric":"absolute log2(R), with R=1 as sign boundary"},
  "component_count":len(components),"word_count":len(words),"holonomy_count":2,
  "results_by_holonomy":results,"previous_reversals":reversals,
  "interpretation_limit":"Descriptive census of enrichment ratios in the finite weighted dataset; no causal, topological-invariance, statistical-significance, or universality claim."}

def main():
 p=argparse.ArgumentParser()
 for n in ("ah71","ab","ah716","ah717","ah720","ah724","ah725"):p.add_argument("--"+n,type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);a=p.parse_args()
 d=analyze(*(load_json(getattr(a,n),n) for n in ("ah71","ab","ah716","ah717","ah720","ah724","ah725")))
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
 print(json.dumps({"status":d["status"],"component_count":d["component_count"],"previous_reversals":d["previous_reversals"],
  "summary":{h:{k:d["results_by_holonomy"][h][k] for k in ("positive_joint_and_defined_R_cells","zero_joint_and_defined_R_cells","undefined_marginal_cells","near_unity")} for h in HOLONOMIES}},sort_keys=True))
if __name__=="__main__":main()
