#!/usr/bin/env python3
"""AH.7.47: exact blocker duality for finite sextuple hypergraphs."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path

MANIFEST_SHA="c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595"
SOURCE_SHA="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"
ACTIVE=("P01","P04","P05","P09","P10","P11","P13","P17","P18","P20","P23","P24","P25")

def load_manifest(path):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=MANIFEST_SHA: raise ValueError("manifest checksum mismatch")
    data=json.loads(raw)
    if data.get("source_sha256")!=SOURCE_SHA or data.get("active_classes")!=list(ACTIVE):
        raise ValueError("manifest provenance or active partition mismatch")
    return data

def normalize(edges, universe=ACTIVE):
    U=set(universe); out=set()
    for edge in edges:
        e=frozenset(edge)
        if not e or not e<=U: raise ValueError("empty edge or label outside universe")
        out.add(e)
    if not out: raise ValueError("empty hypergraph")
    return tuple(sorted(out,key=lambda x:(len(x),tuple(sorted(x)))))

def minimal_transversals(edges, universe=ACTIVE):
    E=normalize(edges,universe); U=tuple(universe); hits=[]
    for k in range(1,len(U)+1):
        for c in itertools.combinations(U,k):
            C=frozenset(c)
            if all(C & e for e in E):
                if not any(frozenset(old)<C for old in hits):
                    hits.append(C)
    return tuple(sorted(hits,key=lambda x:(len(x),tuple(sorted(x)))))

def blocker(edges, universe=ACTIVE):
    return minimal_transversals(edges,universe)

def summarize(edges, universe=ACTIVE):
    E=normalize(edges,universe); B=blocker(E,universe)
    twice=blocker(B,universe)
    original={tuple(sorted(e)) for e in E}
    recovered={tuple(sorted(e)) for e in twice}
    size_hist={}
    for b in B: size_hist[str(len(b))]=size_hist.get(str(len(b)),0)+1
    degree={v:sum(v in e for e in E) for v in universe}
    transversal_degree={v:sum(v in b for b in B) for v in universe}
    return {
      "edge_count":len(E),"edge_size_histogram":{str(k):sum(len(e)==k for e in E) for k in sorted({len(e) for e in E})},
      "minimal_transversal_count":len(B),"transversal_size_histogram":size_hist,
      "minimal_transversals":[sorted(b) for b in B],
      "class_edge_degrees":degree,"class_blocker_degrees":transversal_degree,
      "blocker_involution":{"recovered_edge_count":len(recovered),"exact_recovery":recovered==original,
        "missing_edges":[list(x) for x in sorted(original-recovered)],
        "extra_edges":[list(x) for x in sorted(recovered-original)]}
    }

def analyze(manifest):
    families={}
    expected={("{1,4}","0.01"):48,("{2,3}","0.01"):45,("union","0.01"):52,
              ("{1,4}","0.1"):8,("{2,3}","0.1"):2,("union","0.1"):8}
    for threshold in ("0.01","0.1"):
        by_h={}
        for h in ("{1,4}","{2,3}"):
            edges=manifest["thresholds"][h][threshold]
            if len(edges)!=expected[(h,threshold)]: raise ValueError(f"family size mismatch: {h}/{threshold}")
            by_h[h]=summarize(edges)
        union=sorted({tuple(x) for h in ("{1,4}","{2,3}") for x in manifest["thresholds"][h][threshold]})
        if len(union)!=expected[("union",threshold)]: raise ValueError(f"union size mismatch: {threshold}")
        by_h["union"]=summarize(union)
        families[threshold]=by_h
    if not all(v["blocker_involution"]["exact_recovery"] for t in families.values() for v in t.values()):
        raise AssertionError("blocker involution failed")
    return {"status":"validated","stage":"AH.7.47","source_sha256":SOURCE_SHA,"manifest_sha256":MANIFEST_SHA,
      "active_classes":list(ACTIVE),"results_by_threshold":families,
      "interpretation_limit":"Blocker duality is exact for these finite labelled hypergraphs; it is not a topological invariant, causal explanation, or statement about unobserved thresholds."}

def main():
    p=argparse.ArgumentParser();p.add_argument("--manifest",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    result=analyze(load_manifest(a.manifest));a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({t:{h:{"edges":v["edge_count"],"blocker":v["minimal_transversal_count"],"sizes":v["transversal_size_histogram"],"duality":v["blocker_involution"]["exact_recovery"]} for h,v in fam.items()} for t,fam in result["results_by_threshold"].items()},sort_keys=True))
if __name__=="__main__": main()
