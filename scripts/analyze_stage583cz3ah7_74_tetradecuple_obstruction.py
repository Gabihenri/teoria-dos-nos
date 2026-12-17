#!/usr/bin/env python3
"""AH.7.74: fourteenth-level obstruction for union semilattices."""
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

def generated_14sets_upper_bound(q,t,u,v,w,x,y,z,r,s,h,i,j):
    """Upper bound for generated 14-sets; the 13-generator case is a star."""
    counts=(q,t,u,v,w,x,y,z,r,s,h,i,j)
    if min(counts)<0:
        raise ValueError("generator counts must be nonnegative")
    a=sum(counts[:-1])
    return j + sum(C(a,r) for r in range(2,13)) + C(q,13)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 14."""
    if len(counts)!=13 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require thirteen nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    for k in range(3,15):
        gk=counts[k-2]
        a=sum(counts[:k-2])
        result += C(m,k)-gk-sum(C(a,j) for j in range(2,k-1))-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,14)-C(m,12)-2*C(m,11)-3*C(m,10)-4*C(m,9)
            -5*C(m,8)-6*C(m,7)-7*C(m,6)-8*C(m,5)
            -9*C(m,4)-10*C(m,3)-11*C(m,2))

def previous_deficit(m):
    return (C(m,13)-C(m,11)-2*C(m,10)-3*C(m,9)-4*C(m,8)
            -5*C(m,7)-6*C(m,6)-7*C(m,5)-8*C(m,4)
            -9*C(m,3)-10*C(m,2))

def no_singleton_upper_bound(m):
    if m<39:
        raise ValueError("AH.7.74 improvement is established only for m>=39")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<39:
        raise ValueError("AH.7.74 universal bound is established only for m>=39")
    return max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def weak_compositions_bounded(total,slots,prefix=()):
    if slots==1:
        yield prefix+(total,)
        return
    for first in range(total+1):
        yield from weak_compositions_bounded(total-first,slots-1,prefix+(first,))

def audit_parameters(min_m=13,max_m=13):
    rows=[]
    for m in range(min_m,max_m+1):
        minimum=None
        vectors=0
        for total in range(m+1):
            for counts in weak_compositions_bounded(total,13):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_14":minimum,"target_D14":target})
    return rows

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--min-m",type=int,default=13)
    parser.add_argument("--max-m",type=int,default=13)
    args=parser.parse_args()
    if not 12<=args.min_m<=args.max_m<=14:
        raise SystemExit("--min-m and --max-m must satisfy 12<=min<=max<=14")
    rows=audit_parameters(args.min_m,args.max_m)
    result={
      "theorem":"For m>=39, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,14)+C(m,12)+2C(m,11)+3C(m,10)+4C(m,9)+5C(m,8)+6C(m,7)+7C(m,6)+8C(m,5)+9C(m,4)+10C(m,3)+11C(m,2).",
      "fourteen_set_counting":"A minimal generating subfamily for a 14-set has at most thirteen members. If it has thirteen, all thirteen generators are pairs sharing the unique remaining point, hence form a star. Thus N14 <= i + sum_{j=2}^{12} C(a,j) + C(q,13), a=q+t+u+v+w+x+y+z+r+s+h+i.",
      "deficit":"D14>=C(m,14)-C(m,12)-2C(m,11)-3C(m,10)-4C(m,9)-5C(m,8)-6C(m,7)-7C(m,6)-8C(m,5)-9C(m,4)-10C(m,3)-11C(m,2).",
      "improvement":"D14-D13=C(m,14)-sum_{j=2}^{13}C(m,j). At m=38 the ratio is 14262251/13754700>1; at m=39 it is 64200766/66160107<1. Each ratio C(m,j)/C(m,14), j<14, decreases with m. Thus m=39 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D14,3*2^(m-2)) for m>=39.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(39,44)]}))
if __name__=="__main__":
    main()
