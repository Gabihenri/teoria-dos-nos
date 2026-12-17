#!/usr/bin/env python3
"""AH.7.60: isomorphism classes of small extremizers and cycle-cover formula."""
from __future__ import annotations
import argparse, itertools, json, math
from collections import Counter
from pathlib import Path

def edges_from_mask(m,n,mask):
    return [(i,j) for q,(i,j) in enumerate(itertools.product(range(m),range(n))) if mask>>q&1]

def adjacency(m,n,edges):
    a=[set() for _ in range(m+n)]
    for i,j in edges:
        if not (0<=i<m and 0<=j<n): raise ValueError("edge endpoint out of range")
        a[i].add(m+j); a[m+j].add(i)
    return a

def connected_no_isolates(m,n,edges):
    if m<1 or n<1:return False
    a=adjacency(m,n,edges)
    if any(not x for x in a):return False
    seen={0}; todo=[0]
    while todo:
        v=todo.pop()
        for w in a[v]-seen:seen.add(w);todo.append(w)
    return len(seen)==m+n

def mu(m,n,edges):
    neigh=[0]*m
    for i,j in edges:neigh[i]|=1<<j
    full=(1<<n)-1; total=0
    for A in range(1<<m):
        free=full
        for i in range(m):
            if not(A>>i&1):free &= ~neigh[i]
        if all(not(A>>i&1) or (neigh[i]&free) for i in range(m)):total+=1
    return total

def canonical_code(m,n,edges):
    """Canonical bipartite adjacency bitmask under S_m x S_n."""
    best=None
    for p in itertools.permutations(range(m)):
      for q in itertools.permutations(range(n)):
        code=0
        for i,j in edges:code |= 1<<(p[i]*n+q[j])
        if best is None or code<best:best=code
    return best

def decode_code(m,n,code):
    return edges_from_mask(m,n,code)

def extremal_isomorphism_census(m,n):
    maximum=-1; classes=Counter()
    for mask in range(1,1<<(m*n)):
        edges=edges_from_mask(m,n,mask)
        if not connected_no_isolates(m,n,edges):continue
        value=mu(m,n,edges)
        if value>maximum:maximum=value;classes=Counter()
        if value==maximum:classes[canonical_code(m,n,edges)]+=1
    return {"m":m,"n":n,"maximum_mu":maximum,
      "labelled_maximizers":sum(classes.values()),
      "isomorphism_classes":[{"canonical_edges":decode_code(m,n,c),"labelled_copies":v}
                             for c,v in sorted(classes.items())]}

def cycle_formula(n):
    if n<4 or n%2:raise ValueError("n must be even and at least 4")
    return sum((n//k)*math.comb(k,n-2*k)
               for k in range((n+2)//3,(n//2)+1))

def cycle_direct(n):
    """Count maximal independent sets of C_n by exact bit enumeration."""
    if n<4 or n%2:raise ValueError("n must be even and at least 4")
    count=0
    for mask in range(1<<n):
        if any((mask>>i&1) and (mask>>((i+1)%n)&1) for i in range(n)):
            continue
        if all((mask>>i&1) or (mask>>((i-1)%n)&1) or
               (mask>>((i+1)%n)&1) for i in range(n)):
            count+=1
    return count

def run():
    small=[extremal_isomorphism_census(3,3),extremal_isomorphism_census(4,4)]
    cycles=[{"vertices":n,"formula":cycle_formula(n),
             "direct_count":cycle_direct(n)} for n in range(4,22,2)]
    assert small[0]["maximum_mu"]==5 and small[0]["labelled_maximizers"]==78
    assert len(small[0]["isomorphism_classes"])==4
    assert [x["labelled_copies"] for x in small[0]["isomorphism_classes"]]==[18,18,36,6]
    assert small[1]["maximum_mu"]==10 and small[1]["labelled_maximizers"]==72
    assert len(small[1]["isomorphism_classes"])==1
    assert all(x["formula"]==x["direct_count"] for x in cycles)
    return {"scope":"all labelled connected bipartite simple graphs for 3x3 and 4x4; exact bipartition-preserving isomorphism; cycle formula cross-checked by direct enumeration",
            "extremizers":small,"cycle_counts":cycles}

def main():
    p=argparse.ArgumentParser();p.add_argument("--output",type=Path,required=True)
    a=p.parse_args();result=run()
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"extremizer_classes":[(x["m"],x["n"],x["maximum_mu"],len(x["isomorphism_classes"])) for x in result["extremizers"]],
                      "cycle_counts":[(x["vertices"],x["formula"]) for x in result["cycle_counts"]]}))
if __name__=="__main__":main()
