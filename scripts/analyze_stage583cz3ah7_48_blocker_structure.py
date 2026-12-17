#!/usr/bin/env python3
"""AH.7.48: intersection, support and inclusion structure of blocker families."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path

MANIFEST_SHA="c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595"
SOURCE_SHA="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"
ACTIVE=("P01","P04","P05","P09","P10","P11","P13","P17","P18","P20","P23","P24","P25")

def load_manifest(path):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=MANIFEST_SHA: raise ValueError("manifest checksum mismatch")
    d=json.loads(raw)
    if d.get("source_sha256")!=SOURCE_SHA or d.get("active_classes")!=list(ACTIVE):
        raise ValueError("manifest provenance or active partition mismatch")
    return d

def normalize(edges, universe=ACTIVE):
    U=set(universe); out=set()
    for edge in edges:
        e=frozenset(edge)
        if not e or not e<=U: raise ValueError("empty edge or label outside universe")
        out.add(e)
    if not out: raise ValueError("empty hypergraph")
    return tuple(sorted(out,key=lambda x:(len(x),tuple(sorted(x)))))

def blocker(edges, universe=ACTIVE):
    E=normalize(edges,universe); U=tuple(universe); hits=[]
    for k in range(1,len(U)+1):
        for c in itertools.combinations(U,k):
            C=frozenset(c)
            if all(C & e for e in E) and not any(frozenset(old)<C for old in hits):
                hits.append(C)
    return tuple(sorted(hits,key=lambda x:(len(x),tuple(sorted(x)))))

def summarize(edges, universe=ACTIVE):
    E=normalize(edges,universe); B=blocker(E,universe)
    ordered=sorted(B,key=lambda x:(len(x),tuple(sorted(x))))
    size_hist={str(k):sum(len(x)==k for x in B) for k in sorted({len(x) for x in B})}
    freq={v:sum(v in x for x in B) for v in universe}
    support={}
    for v in universe:
        support[v]=[i for i,x in enumerate(ordered) if v in x]
    signatures={}
    for v,indices in support.items():
        key=",".join(map(str,indices))
        signatures.setdefault(key,[]).append(v)
    identical=[v for v in signatures.values() if len(v)>1]
    intersection_hist={}
    pair_count=0; comparable=0; strict_inclusion=0
    cooccurrence={}
    for i,a in enumerate(ordered):
        A=set(a)
        for b in ordered[i+1:]:
            Bset=set(b); pair_count+=1
            q=len(A & Bset); intersection_hist[str(q)]=intersection_hist.get(str(q),0)+1
            if A<=Bset or Bset<=A:
                comparable+=1
                if A!=Bset: strict_inclusion+=1
    for a,b in itertools.combinations(universe,2):
        cooccurrence[a+"-"+b]=sum(a in x and b in x for x in ordered)
    mean_intersection=(sum(int(k)*v for k,v in intersection_hist.items())/pair_count) if pair_count else 0.0
    # Blockers of a clutter form an antichain; nonzero inclusion counts flag a defect.
    if comparable or strict_inclusion:
        raise AssertionError("blocker family is not an antichain")
    return {
      "edge_count":len(E),"blocker_count":len(B),"blocker_size_histogram":size_hist,
      "class_frequency_in_blockers":freq,
      "identical_support_equivalence_classes":identical,
      "unordered_blocker_pairs":pair_count,"pairwise_intersection_histogram":intersection_hist,
      "mean_pairwise_intersection":mean_intersection,
      "comparable_blocker_pairs":comparable,"strict_inclusion_pairs":strict_inclusion,
      "top_class_pair_cooccurrence":dict(sorted(cooccurrence.items(),key=lambda x:(-x[1],x[0]))[:10]),
      "blocker_sets":[sorted(x) for x in ordered]
    }

def analyze(manifest):
    expected={("{1,4}","0.01"):48,("{2,3}","0.01"):45,("{1,4}","0.1"):8,("{2,3}","0.1"):2}
    result={}
    for t in ("0.01","0.1"):
        left=manifest["thresholds"]["{1,4}"][t]; right=manifest["thresholds"]["{2,3}"][t]
        for h,edges in (("{1,4}",left),("{2,3}",right)):
            if len(edges)!=expected[(h,t)]: raise ValueError("source family size mismatch")
        families={"{1,4}":summarize(left),"{2,3}":summarize(right)}
        union=sorted({tuple(x) for x in left+right})
        families["union"]=summarize(union)
        A={tuple(x) for x in families["{1,4}"]["blocker_sets"]}
        B={tuple(x) for x in families["{2,3}"]["blocker_sets"]}
        common=len(A&B); union_b=len(A|B)
        families["cross_holonomy_blocker_overlap"]={
          "common_blockers":common,"union_blockers":union_b,
          "jaccard":common/union_b
        }
        result[t]=families
    return {"status":"validated","stage":"AH.7.48","source_sha256":SOURCE_SHA,
      "manifest_sha256":MANIFEST_SHA,"active_classes":list(ACTIVE),
      "results_by_threshold":result,
      "interpretation_limit":"Support equivalence, intersections and blocker antichains describe finite labelled hypergraphs only; they are not causal claims or topological invariants."}

def main():
    p=argparse.ArgumentParser();p.add_argument("--manifest",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    r=analyze(load_manifest(a.manifest));a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(r,indent=2,sort_keys=True)+"\\n")
    print(json.dumps({t:{h:{"edges":v["edge_count"],"blockers":v["blocker_count"],"support":v["class_frequency_in_blockers"],"intersections":v["pairwise_intersection_histogram"],"identical_support":v["identical_support_equivalence_classes"]} for h,v in f.items() if h!="cross_holonomy_blocker_overlap"}|{"overlap":f["cross_holonomy_blocker_overlap"]} for t,f in r["results_by_threshold"].items()},sort_keys=True))
if __name__=="__main__": main()
