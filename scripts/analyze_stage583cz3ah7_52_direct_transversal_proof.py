#!/usr/bin/env python3
"""AH.7.52: direct symbolic derivation of the minimal transversals."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path

MANIFEST_SHA="c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595"
SOURCE_SHA="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"
ACTIVE=("P01","P04","P05","P09","P10","P11","P13","P17","P18","P20","P23","P24","P25")
LEFT=frozenset(("P01","P10","P13","P17"))
RIGHT=frozenset(("P04","P05","P11","P18"))
COMMON=frozenset(("P20","P24"))
TARGET=("{2,3}","0.1")

def load_manifest(path):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=MANIFEST_SHA:
        raise ValueError("manifest SHA-256 mismatch")
    data=json.loads(raw)
    if data.get("source_sha256")!=SOURCE_SHA or tuple(data.get("active_classes",()))!=ACTIVE:
        raise ValueError("source provenance or active universe mismatch")
    return data

def minimal_transversals_bruteforce(edges, universe):
    edges=tuple(frozenset(e) for e in edges)
    out=[]
    for k in range(1,len(universe)+1):
        for c in itertools.combinations(universe,k):
            C=frozenset(c)
            if all(C & e for e in edges) and not any(B<C for B in out):
                out.append(C)
    return tuple(sorted(out,key=lambda x:(len(x),tuple(sorted(x)))))

def derive(data):
    raw_edges=data["thresholds"][TARGET[0]][TARGET[1]]
    edges=tuple(frozenset(e) for e in raw_edges)
    expected_edges={LEFT|COMMON,RIGHT|COMMON}
    if len(edges)!=2 or set(edges)!=expected_edges:
        raise ValueError("the target hypergraph is not exactly the asserted two-edge structure")
    universe=tuple(data["active_classes"])
    analytic={frozenset((x,)) for x in COMMON}
    analytic|={frozenset((l,r)) for l in LEFT for r in RIGHT}
    brute=set(minimal_transversals_bruteforce(edges,universe))
    if analytic!=brute:
        raise AssertionError("analytic transversal classification disagrees with exhaustive enumeration")
    return {
      "status":"validated","stage":"AH.7.52",
      "manifest_sha256":MANIFEST_SHA,"source_sha256":SOURCE_SHA,
      "hypergraph":{
        "edge_count":2,
        "S1":sorted(LEFT|COMMON),
        "S2":sorted(RIGHT|COMMON),
        "intersection":sorted((LEFT|COMMON)&(RIGHT|COMMON)),
        "left_private_part":sorted(LEFT),
        "right_private_part":sorted(RIGHT)
      },
      "theorem":{
        "minimal_transversal_family":"{{P20},{P24}} union {{l,r}: l in L, r in R}",
        "singleton_minimal_transversals":[["P20"],["P24"]],
        "cross_pair_count":len(LEFT)*len(RIGHT),
        "cross_pairs":[sorted((l,r)) for l in sorted(LEFT) for r in sorted(RIGHT)],
        "total_minimal_transversal_count":len(analytic),
        "blocker_size_histogram":{"1":2,"2":16},
        "proof":"A transversal must meet both S1 and S2. A singleton does so exactly when it lies in their intersection COMMON={P20,P24}. If a minimal transversal contains neither common element, it must contain at least one element of LEFT to meet S1 and at least one element of RIGHT to meet S2. Every pair {l,r} with l in LEFT and r in RIGHT meets both edges and is inclusion-minimal because neither singleton meets both. Any transversal with more than two elements and no common element contains one such cross-pair, so cannot be minimal."
      },
      "independent_check":{
        "exhaustive_enumeration_count":len(brute),
        "analytic_equals_exhaustive":analytic==brute,
        "all_16_cross_pairs_verified":all(frozenset((l,r)) in brute for l in LEFT for r in RIGHT)
      },
      "relation_explanation":{
        "identity":"sum_{l in L} incidence_row(l) = sum_{r in R} incidence_row(r)",
        "reason":"Each of the 16 cross-pair blockers contains exactly one element from each side; the two singleton blockers P20 and P24 contain neither side.",
        "derived_graph":"K_4,4"
      },
      "scope":"Exact theorem for this two-edge hypergraph at threshold 0.1; no extension to other thresholds or topological invariance is claimed."
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--manifest",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    result=derive(load_manifest(a.manifest))
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"edge_count":2,"minimal_transversals":18,
      "singletons":2,"cross_pairs":16,"analytic_equals_exhaustive":True}))
if __name__=="__main__": main()
