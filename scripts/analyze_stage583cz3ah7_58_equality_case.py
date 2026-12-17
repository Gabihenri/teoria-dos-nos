#!/usr/bin/env python3
"""AH.7.58: certify the equality case in the bipartite minimal-cover bound."""
from __future__ import annotations
import argparse, itertools, json
from pathlib import Path

def connected_no_isolates(m, n, edges):
    if m < 1 or n < 1: return False
    adj=[set() for _ in range(m+n)]
    for i,j in edges:
        if not (0<=i<m and 0<=j<n): return False
        adj[i].add(m+j); adj[m+j].add(i)
    if any(not x for x in adj): return False
    seen={0}; stack=[0]
    while stack:
        v=stack.pop()
        for w in adj[v]-seen: seen.add(w); stack.append(w)
    return len(seen)==m+n

def minimal_cover_count(m,n,edges):
    vertices=range(m+n); adj=[set() for _ in vertices]
    for i,j in edges: adj[i].add(m+j); adj[m+j].add(i)
    count=0
    for mask in range(1<<(m+n)):
        if not all((mask>>i&1) or (mask>>(m+j)&1) for i,j in edges): continue
        # A vertex in a cover is essential iff it has a neighbor outside the cover.
        if all(any(not (mask>>w&1) for w in adj[v]) for v in vertices if mask>>v&1):
            count+=1
    return count

def every_left_vertex_has_private_leaf(m,n,edges):
    neigh=[set() for _ in range(m+n)]
    for i,j in edges: neigh[i].add(m+j); neigh[m+j].add(i)
    return all(any(len(neigh[r])==1 for r in neigh[i]) for i in range(m))

def extremal_construction(m,n):
    if m<1 or n<=m: raise ValueError("construction requires 1 <= m < n")
    edges={(i,0) for i in range(m)}
    edges.update((i,i+1) for i in range(m))
    for j in range(m+1,n): edges.add((0,j))
    return sorted(edges)

def verify_graph(m,n,edges):
    if not connected_no_isolates(m,n,edges): return {"admissible":False}
    mu=minimal_cover_count(m,n,edges)
    leaf_condition=every_left_vertex_has_private_leaf(m,n,edges)
    return {"admissible":True,"mu":mu,"universal_bound":2**min(m,n),
            "equality":mu==2**min(m,n),"every_left_has_private_leaf":leaf_condition,
            "equality_criterion_matches":(mu==2**min(m,n))==leaf_condition}

def exhaustive_check(max_side=3):
    rows=[]
    for m in range(1,max_side+1):
      for n in range(m,max_side+1):
        total=equal=criterion_failures=0
        all_pairs=list(itertools.product(range(m),range(n)))
        for mask in range(1,1<<len(all_pairs)):
            edges=[e for k,e in enumerate(all_pairs) if mask>>k&1]
            if not connected_no_isolates(m,n,edges): continue
            rec=verify_graph(m,n,edges); total+=1
            equal+=int(rec["equality"]); criterion_failures+=int(not rec["equality_criterion_matches"])
        rows.append({"m":m,"n":n,"connected_graphs":total,"graphs_at_bound":equal,
                     "criterion_failures":criterion_failures})
    return {"scope":"all labelled connected simple bipartite graphs with m<=n<=max_side",
            "max_side":max_side,"checks":rows}

def main():
    p=argparse.ArgumentParser(); p.add_argument("--output",type=Path,required=True); p.add_argument("--max-side",type=int,default=3)
    a=p.parse_args()
    result=exhaustive_check(a.max_side)
    constructions=[]
    for m in range(1,a.max_side+1):
      for n in range(m+1,a.max_side+2):
        edges=extremal_construction(m,n)
        rec=verify_graph(m,n,edges)
        assert rec["mu"]==2**m and rec["equality_criterion_matches"]
        constructions.append({"m":m,"n":n,"edges":[list(e) for e in edges],"mu":rec["mu"]})
    result["constructions"]=constructions
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"checks":result["checks"],"construction_count":len(constructions)}))
if __name__=="__main__": main()
