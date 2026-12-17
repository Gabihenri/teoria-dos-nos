#!/usr/bin/env python3
"""AH.7.54: inverse reconstruction from the blocker of K_mn plus common singletons."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path

MANIFEST_SHA="c7e250ecbd08cb3ae2ee4b57ed90ebec10f652cec256b5e36942105724c1f595"
SOURCE_SHA="769d2f33bc4356293e5637c1029c2d4f3aed1cad711dc6646de03f97d486fadc"

def canonical_family(family):
    return frozenset(frozenset(edge) for edge in family)

def validate_partition(left,right,common):
    L,R,C=map(frozenset,(left,right,common))
    if not L or not R or not C:
        raise ValueError("L, R and C must be nonempty")
    if L&R or L&C or R&C:
        raise ValueError("L, R and C must be pairwise disjoint")
    return L,R,C

def forward_blocker(left,right,common):
    L,R,C=validate_partition(left,right,common)
    return frozenset(
        [frozenset((c,)) for c in C] +
        [frozenset((l,r)) for l in L for r in R]
    )

def brute_minimal_transversals(family, universe=None):
    E=canonical_family(family)
    if not E or any(not edge for edge in E):
        raise ValueError("family and every edge must be nonempty")
    U=tuple(sorted(set(universe if universe is not None else set().union(*E))))
    if not set().union(*E) <= set(U):
        raise ValueError("universe omits vertices occurring in edges")
    result=[]
    for k in range(1,len(U)+1):
        for candidate in itertools.combinations(U,k):
            T=frozenset(candidate)
            if all(T & edge for edge in E) and not any(B<T for B in result):
                result.append(T)
    return frozenset(result)

def inverse_reconstruct(blocker_family, universe=None):
    B=canonical_family(blocker_family)
    if not B or any(not e for e in B):
        raise ValueError("blocker family and edges must be nonempty")
    U=set(universe if universe is not None else set().union(*B))
    if not set().union(*B) <= U:
        raise ValueError("universe omits blocker vertices")
    singleton_edges={e for e in B if len(e)==1}
    pair_edges={e for e in B if len(e)==2}
    if len(singleton_edges)+len(pair_edges)!=len(B):
        raise ValueError("this inverse theorem accepts only singleton and pair blockers")
    C=frozenset(next(iter(e)) for e in singleton_edges)
    vertices=set().union(*pair_edges) if pair_edges else set()
    if not pair_edges or not C:
        raise ValueError("need a nonempty singleton core and nonempty pair graph")
    adjacency={v:set() for v in vertices}
    for e in pair_edges:
        a,b=tuple(e)
        adjacency[a].add(b); adjacency[b].add(a)
    if any(not adjacency[v] for v in vertices):
        raise ValueError("pair graph contains an isolated declared vertex")
    # A complete bipartite graph is connected and bipartite; recover its two sides.
    color={}
    for root in sorted(vertices):
        if root in color: continue
        color[root]=0
        stack=[root]
        while stack:
            v=stack.pop()
            for w in adjacency[v]:
                if w not in color:
                    color[w]=1-color[v]; stack.append(w)
                elif color[w]==color[v]:
                    raise ValueError("pair graph is not bipartite")
    comps=[]
    unseen=set(vertices)
    while unseen:
        root=next(iter(unseen)); comp={root}; stack=[root]; unseen.remove(root)
        while stack:
            v=stack.pop()
            for w in adjacency[v]&unseen:
                unseen.remove(w); comp.add(w); stack.append(w)
        comps.append(comp)
    if len(comps)!=1:
        raise ValueError("pair graph is disconnected; not one K_mn with m,n>=1")
    L=frozenset(v for v in vertices if color[v]==0)
    R=frozenset(vertices-L)
    if not L or not R:
        raise ValueError("pair graph has an empty bipartition")
    expected={frozenset((l,r)) for l in L for r in R}
    if pair_edges!=expected:
        raise ValueError("pair graph is not complete bipartite")
    reconstructed=frozenset((L|C,R|C))
    # Independently apply blocker operation a second time.
    double_blocker=brute_minimal_transversals(B,U)
    if reconstructed!=double_blocker:
        raise AssertionError("inverse formula differs from exhaustive second blocker")
    return {
      "partition":{"L":sorted(L),"R":sorted(R),"C":sorted(C)},
      "input_blocker_count":len(B),
      "pair_graph":{"vertices":len(vertices),"edges":len(pair_edges),
        "is_complete_bipartite":True,"left_size":len(L),"right_size":len(R)},
      "reconstructed_original_hypergraph":[sorted(e) for e in sorted(reconstructed,key=lambda x:tuple(sorted(x)))],
      "double_blocker_equals_reconstruction":double_blocker==reconstructed,
      "unique_within_declared_class":True,
      "proof":"Every transversal of B must contain every c in C because {c} is an edge. Its remaining vertices must form a vertex cover of K_mn. A vertex cover X of K_mn contains all L or all R: otherwise choose l in L\\X and r in R\\X, leaving edge {l,r} uncovered. The inclusion-minimal vertex covers are exactly L and R. Hence b(B)={L∪C,R∪C}.",
      "scope":"Uniqueness holds for finite clutter representatives on the declared active vertex set, with nonempty L,R,C and pair graph exactly one complete bipartite graph."
    }

def verify_forward_inverse(left,right,common):
    L,R,C=validate_partition(left,right,common)
    original=canonical_family((L|C,R|C))
    B=forward_blocker(L,R,C)
    recovered=inverse_reconstruct(B,L|R|C)
    return {"forward_blocker_count":len(B),
      "recovered_original_hypergraph":recovered["reconstructed_original_hypergraph"],
      "round_trip_exact":canonical_family(recovered["reconstructed_original_hypergraph"])==original,
      "inverse_certificate":recovered}

def from_manifest(path):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=MANIFEST_SHA:
        raise ValueError("manifest SHA-256 mismatch")
    data=json.loads(raw)
    if data.get("source_sha256")!=SOURCE_SHA:
        raise ValueError("source provenance mismatch")
    edges=data["thresholds"]["{2,3}"]["0.1"]
    if len(edges)!=2: raise ValueError("expected exactly two original hyperedges")
    E1,E2=map(frozenset,edges)
    C=E1&E2; L=E1-E2; R=E2-E1
    result=verify_forward_inverse(L,R,C)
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
    print(json.dumps({"round_trip_exact":result["round_trip_exact"],
      "forward_blocker_count":result["forward_blocker_count"],
      "recovered_edges":result["recovered_original_hypergraph"]}))
if __name__=="__main__": main()
