#!/usr/bin/env python3
"""AH.7.96: thirty-sixth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse
import json
from functools import lru_cache
from math import comb
from pathlib import Path

def C(n,k):
    return comb(n,k) if n>=k>=0 else 0

@lru_cache(maxsize=None)
def binomial_prefix(n,kmax):
    return sum(C(n,r) for r in range(2,kmax+1))

def generated_36sets_upper_bound(*counts):
    """counts g2,...,g36; the 35-generator extremal case is a star."""
    if len(counts)!=35 or min(counts)<0:
        raise ValueError("require thirty-five nonnegative counts for sizes 2..36")
    q=counts[0]
    a=sum(counts[:-1])
    g36=counts[-1]
    return g36+binomial_prefix(a,34)+C(q,35)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 36."""
    if len(counts)!=35 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require thirty-five nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,37):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<105:
        raise ValueError("AH.7.96 improvement is established only for m>=105")
    return (1<<m)-deficit(36,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<105:
        raise ValueError("AH.7.96 universal bound is established only for m>=105")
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
            for counts in weak_compositions_bounded(total,35):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(36,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_36":minimum,"target_D36":target})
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
      "theorem":"For m>=105, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D36.",
      "thirty_six_set_counting":"A minimal generating subfamily for a 36-set has at most thirty-five members. If it has thirty-five, all generators are pairs sharing the unique remaining point, hence form a star. Thus N36 <= g36 + sum_{r=2}^{34} C(a,r) + C(q,35), a=sum(g2,...,g35), q=g2.",
      "deficit":"D36>=C(m,36)-C(m,34)-2C(m,33)-3C(m,32)-4C(m,31)-5C(m,30)-6C(m,29)-7C(m,28)-8C(m,27)-9C(m,26)-10C(m,25)-11C(m,24)-12C(m,23)-13C(m,22)-14C(m,21)-15C(m,20)-16C(m,19)-17C(m,18)-18C(m,17)-19C(m,16)-20C(m,15)-21C(m,14)-22C(m,13)-23C(m,12)-24C(m,11)-25C(m,10)-26C(m,9)-27C(m,8)-28C(m,7)-29C(m,6)-30C(m,5)-31C(m,4)-32C(m,3)-33C(m,2).",
      "improvement":"D36-D35=C(m,36)-sum_{r=2}^{35} C(m,r). At m=104 the ratio sum/C(m,36)=122643738091815940244395/121779862361311866774699>1; at m=105 it is 2776839477307201356627027814/2831337676761964195313644975<1. Each ratio C(m,r)/C(m,36), r<36, decreases with m. Thus m=105 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D36,3*2^(m-2)) for m>=105.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(105,110)]}))
if __name__=="__main__":
    main()
