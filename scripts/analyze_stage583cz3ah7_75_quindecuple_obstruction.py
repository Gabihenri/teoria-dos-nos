#!/usr/bin/env python3
"""AH.7.75: fifteenth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse
import json
from math import comb
from functools import lru_cache
from pathlib import Path

def C(n,k):
    return comb(n,k) if n>=k else 0

@lru_cache(maxsize=None)
def binomial_prefix(n,kmax):
    return sum(C(n,r) for r in range(2,kmax+1))

def generated_15sets_upper_bound(q,t,u,v,w,x,y,z,r,s,h,i,j):
    """Upper bound for generated 15-sets; the 14-generator case is a star."""
    counts=(q,t,u,v,w,x,y,z,r,s,h,i,j)
    if min(counts)<0:
        raise ValueError("generator counts must be nonnegative")
    a=sum(counts[:-1])
    return j + sum(C(a,k) for k in range(2,14)) + C(q,14)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 15."""
    if len(counts)!=14 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require fourteen nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,16):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,15)-C(m,13)-2*C(m,12)-3*C(m,11)-4*C(m,10)
            -5*C(m,9)-6*C(m,8)-7*C(m,7)-8*C(m,6)
            -9*C(m,5)-10*C(m,4)-11*C(m,3)-12*C(m,2))

def previous_deficit(m):
    return (C(m,14)-C(m,12)-2*C(m,11)-3*C(m,10)-4*C(m,9)
            -5*C(m,8)-6*C(m,7)-7*C(m,6)-8*C(m,5)
            -9*C(m,4)-10*C(m,3)-11*C(m,2))

def no_singleton_upper_bound(m):
    if m<42:
        raise ValueError("AH.7.75 improvement is established only for m>=42")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<42:
        raise ValueError("AH.7.75 universal bound is established only for m>=42")
    return max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def weak_compositions_bounded(total,slots,prefix=()):
    if slots==1:
        yield prefix+(total,)
        return
    for first in range(total+1):
        yield from weak_compositions_bounded(total-first,slots-1,prefix+(first,))

def audit_parameters(min_m=11,max_m=12):
    rows=[]
    for m in range(min_m,max_m+1):
        minimum=None
        vectors=0
        for total in range(m+1):
            for counts in weak_compositions_bounded(total,14):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_15":minimum,"target_D15":target})
    return rows

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--min-m",type=int,default=11)
    parser.add_argument("--max-m",type=int,default=12)
    args=parser.parse_args()
    if not 11<=args.min_m<=args.max_m<=12:
        raise SystemExit("--min-m and --max-m must satisfy 11<=min<=max<=12")
    rows=audit_parameters(args.min_m,args.max_m)
    result={
      "theorem":"For m>=42, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,15)+C(m,13)+2C(m,12)+3C(m,11)+4C(m,10)+5C(m,9)+6C(m,8)+7C(m,7)+8C(m,6)+9C(m,5)+10C(m,4)+11C(m,3)+12C(m,2).",
      "fifteen_set_counting":"A minimal generating subfamily for a 15-set has at most fourteen members. If it has fourteen, all fourteen generators are pairs sharing the unique remaining point, hence form a star. Thus N15 <= j + sum_{r=2}^{13} C(a,r) + C(q,14), a=q+t+u+v+w+x+y+z+r+s+h+i.",
      "deficit":"D15>=C(m,15)-C(m,13)-2C(m,12)-3C(m,11)-4C(m,10)-5C(m,9)-6C(m,8)-7C(m,7)-8C(m,6)-9C(m,5)-10C(m,4)-11C(m,3)-12C(m,2).",
      "improvement":"D15-D14=C(m,15)-sum_{r=2}^{14}C(m,r). At m=41 the ratio is 65513177662/63432274896>1; at m=42 it is 95786202645/98672427616<1. Each ratio C(m,r)/C(m,15), r<15, decreases with m. Thus m=42 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D15,3*2^(m-2)) for m>=42.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(42,47)]}))
if __name__=="__main__":
    main()
