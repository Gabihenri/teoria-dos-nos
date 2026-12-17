#!/usr/bin/env python3
"""AH.7.62: structural union-count bounds and exhaustive singleton stratification."""
from __future__ import annotations
import argparse,itertools,json
from collections import Counter
from pathlib import Path

def incidence_connected(m, family):
    if m < 1 or len(family) != m: return False
    adj=[set() for _ in range(2*m)]
    for j,mask in enumerate(family):
        if mask <= 0 or mask >= (1<<m): return False
        for i in range(m):
            if mask>>i&1:
                adj[i].add(m+j); adj[m+j].add(i)
    if any(not row for row in adj): return False
    seen={0}; stack=[0]
    while stack:
        v=stack.pop()
        for w in adj[v]-seen:
            seen.add(w); stack.append(w)
    return len(seen)==2*m

def union_count(m,family):
    unions={0}
    for mask in family:
        unions |= {u|mask for u in tuple(unions)}
    return len(unions)

def structural_upper_bounds(m):
    if m < 2: return {"no_singletons":None,"has_singleton":None,"universal":2}
    no_singletons=(1<<m)-(m*(m-1)//2)
    has_singleton=3*(1<<(m-2))
    return {"no_singletons":no_singletons,"has_singleton":has_singleton,
            "universal":max(no_singletons,has_singleton)}

def exhaustive_by_singleton_count(m):
    maxima={}; counts=Counter(); witnesses={}
    for family in itertools.product(range(1,1<<m), repeat=m):
        if not incidence_connected(m,family): continue
        s=sum(mask.bit_count()==1 for mask in family)
        value=union_count(m,family)
        counts[s]+=1
        if value>maxima.get(s,-1):
            maxima[s]=value; witnesses[s]=list(family)
    return {"m":m,"connected_families_by_singleton_generators":
            {str(k):counts[k] for k in sorted(counts)},
            "maximum_union_count_by_singleton_generators":
            {str(k):maxima[k] for k in sorted(maxima)},
            "witness_family_masks_by_singleton_generators":
            {str(k):witnesses[k] for k in sorted(witnesses)},
            "overall_maximum":max(maxima.values()) if maxima else None}

def run(max_m=4):
    rows=[exhaustive_by_singleton_count(m) for m in range(1,max_m+1)]
    expected={1:(2,{1:2}),2:(3,{0:2,1:3}),
              3:(5,{0:5,1:5,2:5}),
              4:(10,{0:10,1:9,2:9,3:9})}
    for row in rows:
        m=row["m"]
        if m in expected:
            maximum,by_s=expected[m]
            assert row["overall_maximum"]==maximum
            assert {int(k):v for k,v in row["maximum_union_count_by_singleton_generators"].items()}==by_s
        if m>=2:
            assert structural_upper_bounds(m)["universal"] < (1<<m)
    return {"theorem_bounds":
       {"no_singleton_generators":"mu <= 2^m - binom(m,2)",
        "at_least_one_singleton_generator":"mu <= 3*2^(m-2)",
        "combined":"mu <= max(2^m-binomial(m,2), 3*2^(m-2))"},
       "bounds_by_m":{str(m):structural_upper_bounds(m) for m in range(2,max_m+1)},
       "exhaustive_census":rows,
       "scope":"all ordered m-tuples of nonempty subsets of an m-element universe, with connected incidence graph; exhaustive for m<=4"}

def main():
    p=argparse.ArgumentParser();p.add_argument("--output",type=Path,required=True)
    p.add_argument("--max-m",type=int,default=4);a=p.parse_args()
    if not 1<=a.max_m<=4:raise SystemExit("--max-m must be in 1..4")
    result=run(a.max_m);a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"maxima":[(x["m"],x["overall_maximum"]) for x in result["exhaustive_census"]],
      "singleton_strata":[x["maximum_union_count_by_singleton_generators"] for x in result["exhaustive_census"]]}))
if __name__=="__main__":main()
