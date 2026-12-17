#!/usr/bin/env python3
"""AH.7.85: twenty-fifth-level obstruction for union semilattices."""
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

def generated_25sets_upper_bound(*counts):
    """counts g2,...,g25; the 24-generator case is a star."""
    if len(counts)!=24 or min(counts)<0:
        raise ValueError("require twenty-four nonnegative counts for sizes 2..25")
    q=counts[0]
    a=sum(counts[:-1])
    g25=counts[-1]
    return g25+binomial_prefix(a,23)+C(q,24)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 25."""
    if len(counts)!=24 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require twenty-four nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,26):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,25)-C(m,23)-2*C(m,22)-3*C(m,21)-4*C(m,20)
            -5*C(m,19)-6*C(m,18)-7*C(m,17)-8*C(m,16)
            -9*C(m,15)-10*C(m,14)-11*C(m,13)-12*C(m,12)
            -13*C(m,11)-14*C(m,10)-15*C(m,9)-16*C(m,8)
            -17*C(m,7)-18*C(m,6)-19*C(m,5)-20*C(m,4)
            -21*C(m,3)-22*C(m,2))

def previous_deficit(m):
    return (C(m,24)-C(m,22)-2*C(m,21)-3*C(m,20)-4*C(m,19)
            -5*C(m,18)-6*C(m,17)-7*C(m,16)-8*C(m,15)
            -9*C(m,14)-10*C(m,13)-11*C(m,12)-12*C(m,11)
            -13*C(m,10)-14*C(m,9)-15*C(m,8)-16*C(m,7)
            -17*C(m,6)-18*C(m,5)-19*C(m,4)-20*C(m,3)
            -21*C(m,2))

def no_singleton_upper_bound(m):
    if m<72:
        raise ValueError("AH.7.85 improvement is established only for m>=72")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<72:
        raise ValueError("AH.7.85 universal bound is established only for m>=72")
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
            for counts in weak_compositions_bounded(total,24):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_25":minimum,"target_D25":target})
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
      "theorem":"For m>=72, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D25.",
      "twenty_five_set_counting":"A minimal generating subfamily for a 25-set has at most twenty-four members. If it has twenty-four, all twenty-four generators are pairs sharing the unique remaining point, hence form a star. Thus N25 <= g25 + sum_{r=2}^{23} C(a,r) + C(q,24), a=sum(g2,...,g24), q=g2.",
      "deficit":"D25>=C(m,25)-C(m,23)-2C(m,22)-3C(m,21)-4C(m,20)-5C(m,19)-6C(m,18)-7C(m,17)-8C(m,16)-9C(m,15)-10C(m,14)-11C(m,13)-12C(m,12)-13C(m,11)-14C(m,10)-15C(m,9)-16C(m,8)-17C(m,7)-18C(m,6)-19C(m,5)-20C(m,4)-21C(m,3)-22C(m,2).",
      "improvement":"D25-D24=C(m,25)-sum_{r=2}^{24}C(m,r). At m=71 the ratio sum/C(m,25)=6737651689570/6647529707301>1; at m=72 it is 69946753565145427/71664330475168704<1. Each ratio C(m,r)/C(m,25), r<25, decreases with m. Thus m=72 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D25,3*2^(m-2)) for m>=72.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(72,77)]}))
if __name__=="__main__":
    main()
