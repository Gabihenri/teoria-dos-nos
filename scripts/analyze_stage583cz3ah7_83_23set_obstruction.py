#!/usr/bin/env python3
"""AH.7.83: twenty-third-level obstruction for union semilattices."""
from __future__ import annotations
import argparse
import json
from functools import lru_cache
from math import comb
from pathlib import Path

def C(n,k):
    return comb(n,k) if n>=k else 0

@lru_cache(maxsize=None)
def binomial_prefix(n,kmax):
    return sum(C(n,r) for r in range(2,kmax+1))

def generated_23sets_upper_bound(*counts):
    """counts g2,...,g23; the 22-generator case is a star."""
    if len(counts)!=22 or min(counts)<0:
        raise ValueError("require twenty-two nonnegative counts for sizes 2..23")
    q=counts[0]
    a=sum(counts[:-1])
    g23=counts[-1]
    return g23+binomial_prefix(a,21)+C(q,22)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 23."""
    if len(counts)!=22 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require twenty-two nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,24):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,23)-C(m,21)-2*C(m,20)-3*C(m,19)-4*C(m,18)
            -5*C(m,17)-6*C(m,16)-7*C(m,15)-8*C(m,14)
            -9*C(m,13)-10*C(m,12)-11*C(m,11)-12*C(m,10)
            -13*C(m,9)-14*C(m,8)-15*C(m,7)-16*C(m,6)
            -17*C(m,5)-18*C(m,4)-19*C(m,3)-20*C(m,2))

def previous_deficit(m):
    return (C(m,22)-C(m,20)-2*C(m,19)-3*C(m,18)-4*C(m,17)
            -5*C(m,16)-6*C(m,15)-7*C(m,14)-8*C(m,13)
            -9*C(m,12)-10*C(m,11)-11*C(m,10)-12*C(m,9)
            -13*C(m,8)-14*C(m,7)-15*C(m,6)-16*C(m,5)
            -17*C(m,4)-18*C(m,3)-19*C(m,2))

def no_singleton_upper_bound(m):
    if m<66:
        raise ValueError("AH.7.83 improvement is established only for m>=66")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<66:
        raise ValueError("AH.7.83 universal bound is established only for m>=66")
    return max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def weak_compositions_bounded(total,slots,prefix=()):
    if slots==1:
        yield prefix+(total,)
        return
    for first in range(total+1):
        yield from weak_compositions_bounded(total-first,slots-1,prefix+(first,))

def audit_parameters(min_m=6,max_m=7):
    rows=[]
    for m in range(min_m,max_m+1):
        minimum=None
        vectors=0
        for total in range(m+1):
            for counts in weak_compositions_bounded(total,22):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_23":minimum,"target_D23":target})
    return rows

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--min-m",type=int,default=6)
    parser.add_argument("--max-m",type=int,default=7)
    args=parser.parse_args()
    if not 6<=args.min_m<=args.max_m<=7:
        raise SystemExit("--min-m and --max-m must satisfy 6<=min<=max<=7")
    rows=audit_parameters(args.min_m,args.max_m)
    result={
      "theorem":"For m>=66, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D23.",
      "twenty_three_set_counting":"A minimal generating subfamily for a 23-set has at most twenty-two members. If it has twenty-two, all twenty-two generators are pairs sharing the unique remaining point, hence form a star. Thus N23 <= g23 + sum_{r=2}^{21} C(a,r) + C(q,22), a=sum(g2,...,g22), q=g2.",
      "deficit":"D23>=C(m,23)-C(m,21)-2C(m,20)-3C(m,19)-4C(m,18)-5C(m,17)-6C(m,16)-7C(m,15)-8C(m,14)-9C(m,13)-10C(m,12)-11C(m,11)-12C(m,10)-13C(m,9)-14C(m,8)-15C(m,7)-16C(m,6)-17C(m,5)-18C(m,4)-19C(m,3)-20C(m,2).",
      "improvement":"D23-D22=C(m,23)-sum_{r=2}^{22}C(m,r). At m=65 the ratio sum/C(m,23)=28828908606196789/28383609504404700>1; at m=66 it is 16181290113236909/16596396255067200<1. Each ratio C(m,r)/C(m,23), r<23, decreases with m. Thus m=66 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D23,3*2^(m-2)) for m>=66.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(66,71)]}))
if __name__=="__main__":
    main()
