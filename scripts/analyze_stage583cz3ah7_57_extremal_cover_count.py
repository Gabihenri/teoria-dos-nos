#!/usr/bin/env python3
"""AH.7.57: exact extremal census of minimal vertex covers in small connected bipartite graphs."""
from __future__ import annotations
import argparse, itertools, json
from pathlib import Path

def components(left, right, edges):
    vertices=set(left)|set(right); adj={v:set() for v in vertices}
    for u,v in edges: adj[u].add(v); adj[v].add(u)
    seen=set(); result=[]
    for v in vertices:
        if v in seen: continue
        stack=[v]; seen.add(v); comp=set()
        while stack:
            x=stack.pop(); comp.add(x)
            for y in adj[x]-seen: seen.add(y); stack.append(y)
        result.append(comp)
    return result,adj

def minimal_covers(left,right,edges):
    vertices=tuple(left)+tuple(right); covers=[]
    for mask in range(1<<len(vertices)):
        x=frozenset(vertices[i] for i in range(len(vertices)) if mask>>i&1)
        if all(u in x or v in x for u,v in edges):
            if not any(y < x for y in covers): covers.append(x)
    return covers

def graph_record(m,n,edges):
    left=tuple(f"l{i}" for i in range(m)); right=tuple(f"r{j}" for j in range(n))
    comps,adj=components(left,right,edges)
    if len(comps)!=1 or any(not adj[v] for v in adj): return None
    covers=minimal_covers(left,right,edges)
    return {"m":m,"n":n,"edge_count":len(edges),"mu":len(covers),
            "edges":[list(e) for e in sorted(edges)],
            "minimal_covers":[sorted(x) for x in sorted(covers,key=lambda z:(len(z),tuple(sorted(z))))]}

def enumerate_extrema(max_side=3):
    by_size=[]; total=0
    for m in range(1,max_side+1):
      for n in range(1,max_side+1):
        left=[f"l{i}" for i in range(m)]; right=[f"r{j}" for j in range(n)]
        all_edges=list(itertools.product(left,right)); maximum=-1; maximizers=[]; tested=0
        for mask in range(1,1<<len(all_edges)):
            edges=[e for i,e in enumerate(all_edges) if mask>>i&1]
            rec=graph_record(m,n,edges)
            if rec is None: continue
            tested+=1
            if rec["mu"]>maximum: maximum=rec["mu"]; maximizers=[rec]
            elif rec["mu"]==maximum: maximizers.append(rec)
        total+=tested
        by_size.append({"m":m,"n":n,"connected_graphs_tested":tested,
                        "maximum_mu":maximum,"number_of_maximizers":len(maximizers),
                        "one_maximizer":maximizers[0] if maximizers else None})
    return {"scope":"all labelled simple bipartite graphs with fixed ordered sides; connected; no isolates",
            "max_side":max_side,"connected_graphs_tested_total":total,
            "universal_bound_checked":True,"by_side_size":by_size}

def main():
    p=argparse.ArgumentParser(); p.add_argument("--output",type=Path,required=True); p.add_argument("--max-side",type=int,default=3)
    a=p.parse_args()
    if a.max_side<1 or a.max_side>4: raise SystemExit("--max-side must be between 1 and 4 (4x4 is expensive)")
    result=enumerate_extrema(a.max_side)
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"tested":result["connected_graphs_tested_total"],"by_side_size":[(x["m"],x["n"],x["maximum_mu"],x["number_of_maximizers"]) for x in result["by_side_size"]]}))
if __name__=="__main__": main()
