#!/usr/bin/env python3
"""AH.7.97: thirty-seventh-level obstruction for union semilattices."""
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

def generated_37sets_upper_bound(*counts):
    """counts g2,...,g37; the 36-generator extremal case is a star."""
    if len(counts)!=36 or min(counts)<0:
        raise ValueError("require thirty-six nonnegative counts for sizes 2..37")
    q=counts[0]
    a=sum(counts[:-1])
    g37=counts[-1]
    return g37+binomial_prefix(a,35)+C(q,36)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 37."""
    if len(counts)!=36 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require thirty-six nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,38):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<108:
        raise ValueError("AH.7.97 improvement is established only for m>=108")
    return (1<<m)-deficit(37,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<108:
        raise ValueError("AH.7.97 universal bound is established only for m>=108")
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
            for counts in weak_compositions_bounded(total,36):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(37,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_37":minimum,"target_D37":target})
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
      "theorem":"For m>=108, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D37.",
      "thirty_seven_set_counting":"A minimal generating subfamily for a 37-set has at most thirty-six members. If it has thirty-six, all generators are pairs sharing the unique remaining point, hence form a star. Thus N37 <= g37 + sum_{r=2}^{35} C(a,r) + C(q,36), a=sum(g2,...,g36), q=g2.",
      "deficit":"D37>=C(m,37)-C(m,35)-2C(m,34)-3C(m,33)-4C(m,32)-5C(m,31)-6C(m,30)-7C(m,29)-8C(m,28)-9C(m,27)-10C(m,26)-11C(m,25)-12C(m,24)-13C(m,23)-14C(m,22)-15C(m,21)-16C(m,20)-17C(m,19)-18C(m,18)-19C(m,17)-20C(m,16)-21C(m,15)-22C(m,14)-23C(m,13)-24C(m,12)-25C(m,11)-26C(m,10)-27C(m,9)-28C(m,8)-29C(m,7)-30C(m,6)-31C(m,5)-32C(m,4)-33C(m,3)-34C(m,2).",
      "improvement":"D37-D36=C(m,37)-sum_{r=2}^{36} C(m,r). At m=107 the ratio sum/C(m,37)=140497331325630453209053/139554966405748666490445>1; at m=108 it is 1037595336406930079594022563/1057582915555091612636378520<1. Each ratio C(m,r)/C(m,37), r<37, decreases with m. Thus m=108 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D37,3*2^(m-2)) for m>=108.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(108,113)]}))
if __name__=="__main__":
    main()
