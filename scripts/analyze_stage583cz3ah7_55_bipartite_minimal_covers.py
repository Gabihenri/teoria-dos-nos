#!/usr/bin/env python3
"""AH.7.55: minimal vertex covers of bipartite graphs and inverse blockers."""
from __future__ import annotations
import argparse, itertools, json
from pathlib import Path

def normalize_graph(left,right,edges):
    L,R=tuple(left),tuple(right)
    if not L or not R or len(set(L))!=len(L) or len(set(R))!=len(R) or set(L)&set(R):
        raise ValueError("left and right must be nonempty disjoint vertex sets")
    E=frozenset((a,b) for a,b in edges)
    if any(a not in L or b not in R for a,b in E):
        raise ValueError("every edge must join a left vertex to a right vertex")
    if not E:
        raise ValueError("graph must have at least one edge")
    return L,R,E

def graph_components(L,R,E):
    V=set(L)|set(R); adj={v:set() for v in V}
    for a,b in E: adj[a].add(b); adj[b].add(a)
    seen=set(); components=[]
    for root in sorted(V):
        if root in seen: continue
        stack=[root]; seen.add(root); comp=set()
        while stack:
            v=stack.pop(); comp.add(v)
            for w in adj[v]-seen: seen.add(w); stack.append(w)
        components.append(comp)
    return components,adj

def minimal_vertex_covers(L,R,E):
    V=tuple(L)+tuple(R); result=[]
    for k in range(len(V)+1):
        for tup in itertools.combinations(V,k):
            X=frozenset(tup)
            if all(a in X or b in X for a,b in E):
                if not any(Y < X for Y in result):
                    result.append(X)
    return frozenset(result)

def maximal_independent_sets(L,R,E):
    V=tuple(L)+tuple(R); result=[]
    for k in range(len(V)+1):
        for tup in itertools.combinations(V,k):
            I=frozenset(tup)
            if any(a in I and b in I for a,b in E): continue
            if not any(I < J for J in result):
                result.append(I)
    return frozenset(result)

def audit_graph(left,right,edges,common=()):
    L,R,E=normalize_graph(left,right,edges)
    C=frozenset(common)
    if C & (set(L)|set(R)): raise ValueError("common core must be disjoint")
    if not C: raise ValueError("common core must be nonempty")
    if any(not any(v in edge for edge in E) for v in set(L)|set(R)):
        raise ValueError("graph has isolated vertices; remove them from active bipartition")
    comps,adj=graph_components(L,R,E)
    if len(comps)!=1: raise ValueError("graph must be connected")
    covers=minimal_vertex_covers(L,R,E)
    independent=maximal_independent_sets(L,R,E)
    blockers=frozenset(C|X for X in covers)
    complete=len(E)==len(L)*len(R)
    theorem_prediction=(2 if complete else ">2")
    if (len(covers)==2)!=complete:
        raise AssertionError("two-cover characterization failed")
    return {
      "left":list(L),"right":list(R),"common":sorted(C),
      "edge_count":len(E),"complete_bipartite":complete,
      "minimal_vertex_cover_count":len(covers),
      "minimal_vertex_covers":[sorted(x) for x in sorted(covers,key=lambda x:(len(x),tuple(sorted(x))))],
      "maximal_independent_set_count":len(independent),
      "second_blocker_hyperedge_count":len(blockers),
      "second_blocker":[sorted(x) for x in sorted(blockers,key=lambda x:(len(x),tuple(sorted(x))))],
      "exactly_two_original_hyperedges_recovered":len(covers)==2,
      "theorem":"For a connected bipartite graph with nonempty sides and no isolated vertices, exactly two inclusion-minimal vertex covers occur iff G is complete bipartite. If G is incomplete, choose a missing cross-edge (l,r); {l,r} extends to a maximal independent set meeting both sides, distinct from L and R. Its complement is a third minimal vertex cover. If G is complete, the only maximal independent sets are L and R, so the only minimal covers are R and L.",
      "proof_certificate":{"nonedge":next(([a,b] for a in L for b in R if (a,b) not in E),None),
        "mixed_maximal_independent_sets":[sorted(I) for I in independent if I&set(L) and I&set(R)]},
      "assumptions":["finite simple bipartite graph","connected","both sides nonempty","no isolated vertices","minimality by inclusion"]
    }

def enumerate_small_graphs(max_side=3):
    records=[]; tested=0
    for m in range(1,max_side+1):
      for n in range(1,max_side+1):
        L=tuple(f"l{i}" for i in range(m)); R=tuple(f"r{j}" for j in range(n))
        all_edges=list(itertools.product(L,R))
        for mask in range(1,1<<len(all_edges)):
          E=[e for k,e in enumerate(all_edges) if mask>>k&1]
          comps,adj=graph_components(L,R,E)
          if len(comps)!=1 or any(not adj[v] for v in adj): continue
          covers=minimal_vertex_covers(L,R,E)
          complete=len(E)==m*n
          assert (len(covers)==2)==complete
          tested+=1
          if not complete and len(records)<12:
            records.append({"m":m,"n":n,"edges":[list(e) for e in E],
              "minimal_covers":[sorted(x) for x in covers]})
    return {"max_side":max_side,"connected_graphs_tested":tested,
      "theorem_checks_passed":tested,"incomplete_examples":records}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--enumerate-max-side",type=int,default=3)
    a=p.parse_args()
    result=enumerate_small_graphs(a.enumerate_max_side)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"connected_graphs_tested":result["connected_graphs_tested"],
      "theorem_checks_passed":result["theorem_checks_passed"]}))
if __name__=="__main__": main()
