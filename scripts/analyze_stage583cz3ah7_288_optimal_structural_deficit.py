#!/usr/bin/env python3
"""AH.7.288: general structural deficit and optimal level selection."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m:int,r:int)->int:
    return comb(m,r) if 0<=r<=m else 0

def deficit(k:int,m:int)->int:
    if not 2<=k<=m:
        raise ValueError("require m>=k>=2")
    return C(m,k)-sum((k-1-r)*C(m,r) for r in range(2,k-1))

def delta(k:int,m:int)->int:
    if not 3<=k<=m:
        raise ValueError("require m>=k>=3")
    return deficit(k,m)-deficit(k-1,m)

def deficit_sequence(m:int)->list[int]:
    """Compute D_2,...,D_m in O(m) exact integer operations after binomial setup."""
    if m<2: raise ValueError("require m>=2")
    bins=[C(m,r) for r in range(m+1)]
    values=[0]*(m+1)
    values[2]=bins[2]
    lower_sum=0
    for k in range(3,m+1):
        step=bins[k]-bins[k-1]-lower_sum
        values[k]=values[k-1]+step
        lower_sum += bins[k-1]
    return values

def optimal_level(m:int)->int:
    if m<3: raise ValueError("require m>=3")
    return (m+3)//3

def structural_bound(m:int)->dict[str,int]:
    if m<3: raise ValueError("require m>=3")
    k=optimal_level(m)
    d=deficit(k,m)
    return {"m":m,"optimal_k":k,"deficit":d,
            "no_singleton_union_upper_bound":(1<<m)-d,
            "singleton_union_upper_bound":3*(1<<(m-2)),
            "combined_upper_bound":max((1<<m)-d,3*(1<<(m-2)))}

def generated_level_bound(m:int,k:int,r:int,g_r:int,a:int,q:int)->int:
    """Bound generated r-sets: direct generators + short minimal unions + star exception."""
    if not (m>=k>=r>=2 and 0<=g_r<=m and 0<=q<=a<=m):
        raise ValueError("invalid parameters")
    return g_r+sum(C(a,t) for t in range(2,r-1))+C(q,r-1)

def audit(max_m:int=500)->dict:
    rows=[]
    for m in range(3,max_m+1):
        k=optimal_level(m)
        ds=deficit_sequence(m)[2:]
        best=max(ds)
        winners=[j for j,d in enumerate(ds,start=2) if d==best]
        assert k in winners,(m,k,winners)
        if m!=5: assert winners==[k],(m,k,winners)
        else: assert winners==[2,3]
        # Sign criterion inherited from AH.7.287, including the k=3 boundary.
        for j in range(3,m+1):
            step=ds[j-2]-ds[j-3]
            expected=1 if m>=3*j-3 else (0 if (j==3 and m==5) else -1)
            actual=(step>0)-(step<0)
            assert actual==expected,(m,j,actual,expected)
        rows.append({"m":m,"k_star":k,"maximizing_levels":winners,
                     "D_star":best})
    return {"stage":"AH.7.288","theorem":"For every m>=3, D_k(m) is maximized at k=floor((m+3)/3); the only tie is m=5, where k=2 and k=3 both maximize.",
      "structural_lemma":"For a family of m non-singleton generators on an m-point universe, the number of generated sets of size r is at most g_r + sum_{t=2}^{r-2} C(a_r,t) + C(q,r-1), where g_r counts distinct r-generators, a_r counts distinct generators of sizes 2,...,r-1, and q counts 2-generators. For a minimal subfamily generating an r-set, every generator has a private point; its size t is at most r-1. If t=r-1, all generators are pairs sharing the one remaining point (star exception).",
      "deficit_consequence":"Summing missing levels 1,...,k and using a_r,q<=m and sum_r g_r<=m gives at least D_k(m)=C(m,k)-sum_{r=2}^{k-2}(k-1-r)C(m,r) missing subsets.",
      "connected_singleton_case":"If a singleton generator {x} exists, connected incidence forces x into another generator; pairing each subfamily containing that other generator with the same subfamily plus {x} gives 2^(m-2) disjoint collisions, hence mu<=3*2^(m-2).",
      "combined_bound":"For m>=3 and k*=floor((m+3)/3), mu<=max(2^m-D_k*(m),3*2^(m-2)).",
      "optimality_proof":"AH.7.287 gives D_k-D_{k-1}>0 iff m>=3k-3, except D_3(5)=D_2(5); hence the sequence rises up to k* and falls after it.",
      "finite_audit":{"max_m":max_m,"rows":rows},
      "scope":"The structural counting argument is general and combinatorial. The finite script checks arithmetic and optimizer selection; no equality classification or sharpness claim is made."}

def main()->None:
    p=argparse.ArgumentParser();p.add_argument("--output",type=Path,required=True);p.add_argument("--max-m",type=int,default=500);a=p.parse_args()
    if not 3<=a.max_m<=2000: raise SystemExit("--max-m must be in 3..2000")
    result=audit(a.max_m);a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    sample=[structural_bound(m) for m in (183,303,483,603,669,672)]
    print(json.dumps({"max_m":a.max_m,"sample_bounds":sample}))
if __name__=="__main__":main()
