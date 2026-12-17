#!/usr/bin/env python3
"""AH.7.53: general theorem for minimal transversals of two sets with common core."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path

MANIFEST_SHA="c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595"
SOURCE_SHA="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"
ACTIVE=("P01","P04","P05","P09","P10","P11","P13","P17","P18","P20","P23","P24","P25")

def validate_partition(left,right,common):
    L,R,C=map(frozenset,(left,right,common))
    if not L or not R or not C:
        raise ValueError("L, R and C must all be nonempty")
    if L & R or L & C or R & C:
        raise ValueError("L, R and C must be pairwise disjoint")
    return L,R,C

def analytic_minimal_transversals(left,right,common):
    L,R,C=validate_partition(left,right,common)
    return frozenset(
        [frozenset((c,)) for c in C] +
        [frozenset((l,r)) for l in L for r in R]
    )

def brute_minimal_transversals(edges, universe):
    E=tuple(frozenset(e) for e in edges)
    U=tuple(sorted(set(universe)))
    if not E or any(not e for e in E):
        raise ValueError("hypergraph and every edge must be nonempty")
    result=[]
    for k in range(1,len(U)+1):
        for candidate in itertools.combinations(U,k):
            C=frozenset(candidate)
            if all(C & e for e in E) and not any(B < C for B in result):
                result.append(C)
    return frozenset(result)

def derive_certificate(left,right,common):
    L,R,C=validate_partition(left,right,common)
    S1=L|C; S2=R|C
    analytic=analytic_minimal_transversals(L,R,C)
    brute=brute_minimal_transversals((S1,S2),L|R|C)
    if analytic != brute:
        raise AssertionError("general formula differs from exhaustive enumeration")
    return {
      "theorem":"For nonempty pairwise-disjoint L,R,C, the minimal transversals of {L∪C,R∪C} are exactly {{c}:c∈C} ∪ {{l,r}:l∈L,r∈R}.",
      "partition":{"L":sorted(L),"R":sorted(R),"C":sorted(C)},
      "hyperedges":{"S1":sorted(S1),"S2":sorted(S2),"intersection":sorted(C)},
      "minimal_transversals":{
        "singletons":[[c] for c in sorted(C)],
        "cross_pairs":[sorted((l,r)) for l in sorted(L) for r in sorted(R)],
        "count":len(analytic),
        "formula":"|C| + |L|*|R|"
      },
      "incidence_graph":{
        "graph":"K_{|L|,|R|}",
        "left_degrees":{l:len(R) for l in sorted(L)},
        "right_degrees":{r:len(L) for r in sorted(R)}
      },
      "verification":{
        "exhaustive_count":len(brute),
        "analytic_equals_exhaustive":analytic==brute,
        "minimality_checked":True
      }
    }

def from_manifest(path):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=MANIFEST_SHA:
        raise ValueError("manifest SHA-256 mismatch")
    data=json.loads(raw)
    if data.get("source_sha256")!=SOURCE_SHA or tuple(data.get("active_classes",()))!=ACTIVE:
        raise ValueError("manifest provenance or active universe mismatch")
    edges=data["thresholds"]["{2,3}"]["0.1"]
    if len(edges)!=2:
        raise ValueError("expected exactly two sextuples in target family")
    E1,E2=map(frozenset,edges)
    C=E1&E2
    L=E1-E2
    R=E2-E1
    if L|R|C != E1|E2 or not L or not R or not C:
        raise ValueError("target family does not satisfy the required decomposition")
    result=derive_certificate(L,R,C)
    result["provenance"]={"manifest_sha256":MANIFEST_SHA,"source_sha256":SOURCE_SHA,
      "family":"{2,3}","threshold":"0.1"}
    return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--manifest",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    result=from_manifest(a.manifest)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"partition":result["partition"],
      "minimal_transversal_count":result["minimal_transversals"]["count"],
      "formula":result["minimal_transversals"]["singletons"].__len__(),
      "cross_pairs":len(result["minimal_transversals"]["cross_pairs"]),
      "analytic_equals_exhaustive":result["verification"]["analytic_equals_exhaustive"]}))
if __name__=="__main__": main()
