#!/usr/bin/env python3
"""AH.7.56: count minimal vertex covers and quantify inverse-blocker ambiguity."""
from __future__ import annotations
import argparse,itertools,json
from pathlib import Path

def normalize(left,right,edges):
    L,R=tuple(left),tuple(right)
    if not L or not R or len(set(L))!=len(L) or len(set(R))!=len(R) or set(L)&set(R):
        raise ValueError("nonempty disjoint bipartition required")
    E=frozenset((u,v) for u,v in edges)
    if any(u not in L or v not in R for u,v in E): raise ValueError("invalid bipartite edge")
    return L,R,E

def components(L,R,E):
    V=set(L)|set(R); adj={v:set() for v in V}
    for u,v in E: adj[u].add(v); adj[v].add(u)
    seen=set(); out=[]
    for v in sorted(V):
        if v in seen: continue
        stack=[v]; seen.add(v); comp=set()
        while stack:
            x=stack.pop(); comp.add(x)
            for y in adj[x]-seen: seen.add(y); stack.append(y)
        out.append(comp)
    return out,adj

def minimal_covers(L,R,E):
    V=tuple(L)+tuple(R); covers=[]
    for k in range(len(V)+1):
        for tup in itertools.combinations(V,k):
            X=frozenset(tup)
            if all(u in X or v in X for u,v in E):
                if not any(Y<X for Y in covers): covers.append(X)
    return frozenset(covers)

def maximum_matching_size(L,R,E):
    # Exact augmenting-path algorithm for bipartite graphs.
    adj={u:[] for u in L}
    for u,v in E: adj[u].append(v)
    mate={}
    def augment(u,seen):
        for v in adj[u]:
            if v in seen: continue
            seen.add(v)
            if v not in mate or augment(mate[v],seen):
                mate[v]=u; return True
        return False
    count=0
    for u in L:
        if augment(u,set()): count+=1
    return count

def audit(L,R,E):
    L,R,E=normalize(L,R,E)
    comps,adj=components(L,R,E)
    covers=minimal_covers(L,R,E)
    m,n=len(L),len(R); count=len(covers)
    if any(not adj[v] for v in adj):
        activeL=tuple(v for v in L if adj[v]); activeR=tuple(v for v in R if adj[v])
        raise ValueError("isolated vertices: restrict to active support before counting")
    # A minimal cover is uniquely determined by its intersection with either side:
    # X = A union N(L\\A), where A=X∩L.
    assert count <= 2**min(m,n)
    assert count >= 2
    if len(comps)==1 and len(E)<m*n: assert count>=3
    component_counts=[]
    for comp in comps:
        cl=tuple(v for v in L if v in comp); cr=tuple(v for v in R if v in comp)
        ce={(u,v) for u,v in E if u in comp and v in comp}
        component_counts.append(len(minimal_covers(cl,cr,ce)))
    product=1
    for x in component_counts: product*=x
    assert product==count
    return {"left_size":m,"right_size":n,"edge_count":len(E),
      "component_count":len(comps),"minimal_vertex_cover_count":count,
      "minimal_covers":[sorted(x) for x in sorted(covers,key=lambda x:(len(x),tuple(sorted(x))))],
      "minimum_vertex_cover_size":maximum_matching_size(L,R,E),
      "maximum_matching_size":maximum_matching_size(L,R,E),
      "könig_verified_by_exact_cover_enumeration":min(map(len,covers))==maximum_matching_size(L,R,E),
      "component_cover_counts":component_counts,
      "component_product_equals_global_count":product==count,
      "lower_bound_two":count>=2,
      "connected_incomplete_lower_bound_three":(len(comps)!=1 or len(E)==m*n or count>=3),
      "upper_bound_two_to_min_side":count<=2**min(m,n),
      "ambiguity_bits":__import__("math").log2(count),
      "exactly_two_iff_complete_when_connected":(len(comps)!=1 or (count==2)==(len(E)==m*n))}

def enumerate_connected(max_side=3):
    tested=0; maximum={"count":0}
    for m in range(1,max_side+1):
      for n in range(1,max_side+1):
        L=tuple(f"l{i}" for i in range(m)); R=tuple(f"r{j}" for j in range(n))
        allE=list(itertools.product(L,R))
        for mask in range(1,1<<len(allE)):
          E=[e for i,e in enumerate(allE) if mask>>i&1]
          comps,adj=components(L,R,E)
          if len(comps)!=1 or any(not adj[v] for v in adj): continue
          result=audit(L,R,E); tested+=1
          if result["minimal_vertex_cover_count"]>maximum["count"]:
            maximum={"count":result["minimal_vertex_cover_count"],"m":m,"n":n,"edges":[list(e) for e in E]}
    return {"connected_graphs_tested":tested,"maximum_observed":maximum,
      "bounds_verified_for_all":True}

def main():
    p=argparse.ArgumentParser(); p.add_argument("--output",type=Path,required=True); p.add_argument("--max-side",type=int,default=3)
    a=p.parse_args(); result=enumerate_connected(a.max_side)
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))
if __name__=="__main__": main()
