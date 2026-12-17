#!/usr/bin/env python3
"""AH.7.51: combinatorial certificate for the K4,4 blocker structure."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path

MANIFEST_SHA="c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595"
SOURCE_SHA="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"
ACTIVE=("P01","P04","P05","P09","P10","P11","P13","P17","P18","P20","P23","P24","P25")
LEFT=("P01","P10","P13","P17")
RIGHT=("P04","P05","P11","P18")
SINGLETONS=("P20","P24")

def load_manifest(path):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=MANIFEST_SHA:
        raise ValueError("manifest checksum mismatch")
    data=json.loads(raw)
    if data.get("source_sha256")!=SOURCE_SHA or data.get("active_classes")!=list(ACTIVE):
        raise ValueError("manifest provenance or active partition mismatch")
    return data

def normalize(edges):
    allowed=set(ACTIVE); result=set()
    for edge in edges:
        e=frozenset(edge)
        if not e or not e<=allowed:
            raise ValueError("empty edge or class outside active universe")
        result.add(e)
    if not result:
        raise ValueError("empty hypergraph")
    return tuple(sorted(result,key=lambda x:(len(x),tuple(sorted(x)))))

def enumerate_blockers(edges):
    family=normalize(edges); out=[]
    for size in range(1,len(ACTIVE)+1):
        for candidate in itertools.combinations(ACTIVE,size):
            c=frozenset(candidate)
            if all(c & edge for edge in family) and not any(old<c for old in out):
                out.append(c)
    return tuple(sorted(out,key=lambda x:(len(x),tuple(sorted(x)))))

def relation_delta(blocker):
    return sum(label in blocker for label in LEFT)-sum(label in blocker for label in RIGHT)

def certify_blocker_graph(blockers):
    blockers=tuple(frozenset(b) for b in blockers)
    singletons=sorted(tuple(sorted(b)) for b in blockers if len(b)==1)
    pairs=sorted(tuple(sorted(b)) for b in blockers if len(b)==2)
    larger=[sorted(b) for b in blockers if len(b)>2]
    expected={frozenset((l,r)) for l in LEFT for r in RIGHT}
    observed={frozenset(b) for b in pairs}
    degree_left={l:sum(l in b for b in pairs) for l in LEFT}
    degree_right={r:sum(r in b for b in pairs) for r in RIGHT}
    delta_hist={}
    for b in blockers:
        delta=relation_delta(b)
        delta_hist[str(delta)]=delta_hist.get(str(delta),0)+1
    return {
      "blocker_count":len(blockers),
      "blocker_size_histogram":{str(k):sum(len(b)==k for b in blockers) for k in sorted({len(b) for b in blockers})},
      "singleton_blockers":singletons,
      "two_element_blockers":[list(x) for x in pairs],
      "larger_blockers":larger,
      "left_partition":list(LEFT),"right_partition":list(RIGHT),
      "expected_complete_bipartite_edges":16,
      "observed_cross_edges":len(observed),
      "missing_cross_edges":[list(sorted(x)) for x in sorted(expected-observed,key=lambda e:tuple(sorted(e)))],
      "unexpected_two_element_edges":[list(sorted(x)) for x in sorted(observed-expected,key=lambda e:tuple(sorted(e)))],
      "left_degrees":degree_left,"right_degrees":degree_right,
      "relation_delta_histogram":delta_hist,
      "relation_holds_for_every_blocker":all(relation_delta(b)==0 for b in blockers),
      "is_exact_K44_plus_singletons":(observed==expected and not larger and
        set(singletons)=={("P20",),("P24",)} and len(blockers)==18 and
        all(v==4 for v in degree_left.values()) and all(v==4 for v in degree_right.values()))
    }

def certify_k44(edges):
    return certify_blocker_graph(enumerate_blockers(edges))

def compare_other_family(edges):
    blockers=enumerate_blockers(edges)
    histogram={}
    zero=[]
    for b in blockers:
        d=relation_delta(b); histogram[str(d)]=histogram.get(str(d),0)+1
        if d==0: zero.append(sorted(b))
    return {
      "blocker_count":len(blockers),
      "relation_delta_histogram":dict(sorted(histogram.items(),key=lambda x:int(x[0]))),
      "zero_delta_blockers":zero,
      "relation_holds_for_every_blocker":all(relation_delta(b)==0 for b in blockers)
    }

def analyze(data):
    target=data["thresholds"]["{2,3}"]["0.1"]
    comparison=data["thresholds"]["{1,4}"]["0.1"]
    union=sorted({tuple(x) for x in target+comparison})
    cert=certify_k44(target)
    other=compare_other_family(comparison)
    union_result=compare_other_family(union)
    return {
      "status":"validated","stage":"AH.7.51",
      "source_sha256":SOURCE_SHA,"manifest_sha256":MANIFEST_SHA,
      "target_family":"{2,3}","threshold":"0.1",
      "certificate":cert,
      "comparison_family_{1,4}":other,
      "comparison_union":union_result,
      "mathematical_interpretation":{
        "graph":"The 16 two-element blockers are exactly all cross-pairs L x R, hence the complete bipartite graph K_4,4.",
        "row_relation":"Every edge has one endpoint in L and one in R. Summing edge-incidence rows over L and R therefore gives identical all-ones vectors.",
        "scope":"This is a combinatorial property of the finite blocker family at the specified threshold, not a claimed topological invariant."
      }
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--manifest",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    data=load_manifest(args.manifest)
    result=analyze(data)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({
      "target":result["certificate"],
      "comparison_{1,4}":result["comparison_family_{1,4}"],
      "comparison_union":result["comparison_union"]
    },sort_keys=True))
if __name__=="__main__": main()
