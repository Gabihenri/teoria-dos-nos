#!/usr/bin/env python3
"""AH.7.59: exhaustive extremal census of minimal vertex covers through 4x4."""
from __future__ import annotations
import argparse, itertools, json
from collections import Counter
from pathlib import Path

def decode_edges(m,n,mask):
    return [(i,j) for k,(i,j) in enumerate(itertools.product(range(m),range(n))) if mask>>k&1]

def adjacency(m,n,edges):
    adj=[set() for _ in range(m+n)]
    for i,j in edges:
        if not (0<=i<m and 0<=j<n): raise ValueError("edge endpoint out of range")
        adj[i].add(m+j); adj[m+j].add(i)
    return adj

def connected_no_isolates(m,n,edges):
    if m<1 or n<1: return False
    adj=adjacency(m,n,edges)
    if any(not a for a in adj): return False
    seen={0}; stack=[0]
    while stack:
        v=stack.pop()
        for w in adj[v]-seen: seen.add(w); stack.append(w)
    return len(seen)==m+n

def minimal_cover_count(m,n,edges):
    # A minimum-by-inclusion cover is uniquely determined by A=X∩L.
    # X=A∪N(L\A), and each a∈A needs a private neighbor.
    neigh=[0]*m
    for i,j in edges: neigh[i] |= 1<<j
    full=(1<<n)-1; count=0
    for A in range(1<<m):
        outside=full
        for i in range(m):
            if not (A>>i&1): outside &= ~neigh[i]
        # outside now consists of right vertices not adjacent to L\A.
        if all(not (A>>i&1) or (neigh[i]&outside) for i in range(m)):
            count+=1
    return count

def degree_sequence(m,n,edges):
    adj=adjacency(m,n,edges)
    return sorted(map(len,adj[:m])),sorted(map(len,adj[m:]))

def census(max_side=4):
    rows=[]; total=0
    for m in range(1,max_side+1):
      for n in range(m,max_side+1):
        maximum=-1; maximizers=0; graph_count=0; hist=Counter()
        max_degree_patterns=Counter(); sample=None; all_max_2regular=True
        for mask in range(1,1<<(m*n)):
            edges=decode_edges(m,n,mask)
            if not connected_no_isolates(m,n,edges): continue
            graph_count+=1
            mu=minimal_cover_count(m,n,edges); hist[mu]+=1
            if mu>maximum:
                maximum=mu; maximizers=0; max_degree_patterns=Counter()
                sample=edges; all_max_2regular=True
            if mu==maximum:
                maximizers+=1
                dl,dr=degree_sequence(m,n,edges)
                max_degree_patterns[(tuple(dl),tuple(dr))]+=1
                all_max_2regular &= all(d==2 for d in dl+dr)
        total+=graph_count
        rows.append({"m":m,"n":n,"connected_graphs":graph_count,
          "maximum_mu":maximum,"number_of_maximizers":maximizers,
          "histogram":{str(k):hist[k] for k in sorted(hist)},
          "maximizer_degree_patterns":[{"left":list(k[0]),"right":list(k[1]),"count":v}
                                        for k,v in sorted(max_degree_patterns.items())],
          "all_maximizers_2_regular":all_max_2regular,
          "one_maximizer_edges":sample})
    return {"scope":"all labelled simple bipartite graphs with fixed ordered sides; connected; no isolates",
            "max_side":max_side,"connected_graphs_tested_total":total,"by_side_size":rows}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--max-side",type=int,default=4)
    a=p.parse_args()
    if not 1<=a.max_side<=4: raise SystemExit("--max-side must be in 1..4")
    result=census(a.max_side)
    if a.max_side==4:
        row=next(x for x in result["by_side_size"] if (x["m"],x["n"])==(4,4))
        assert row["connected_graphs"]==36317
        assert row["maximum_mu"]==10 and row["number_of_maximizers"]==72
        assert row["all_maximizers_2_regular"]
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"total":result["connected_graphs_tested_total"],
      "extrema":[(x["m"],x["n"],x["maximum_mu"],x["number_of_maximizers"])
                 for x in result["by_side_size"]]}))
if __name__=="__main__": main()
