#!/usr/bin/env python3
"""AH.7.98: thirty-eighth-level obstruction for union semilattices."""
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

def generated_38sets_upper_bound(*counts):
    """counts g2,...,g38; the 37-generator extremal case is a star."""
    if len(counts)!=37 or min(counts)<0:
        raise ValueError("require thirty-seven nonnegative counts for sizes 2..38")
    q=counts[0]
    a=sum(counts[:-1])
    g38=counts[-1]
    return g38+binomial_prefix(a,36)+C(q,37)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 38."""
    if len(counts)!=37 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require thirty-seven nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,39):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<111:
        raise ValueError("AH.7.98 improvement is established only for m>=111")
    return (1<<m)-deficit(38,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<111:
        raise ValueError("AH.7.98 universal bound is established only for m>=111")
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
            for counts in weak_compositions_bounded(total,37):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(38,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_38":minimum,"target_D38":target})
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
      "theorem":"For m>=111, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D38.",
      "thirty_eight_set_counting":"A minimal generating subfamily for a 38-set has at most thirty-seven members. If it has thirty-seven, all generators are pairs sharing the unique remaining point, hence form a star. Thus N38 <= g38 + sum_{r=2}^{36} C(a,r) + C(q,37), a=sum(g2,...,g37), q=g2.",
      "deficit":"D38>=C(m,38)-C(m,36)-2C(m,35)-3C(m,34)-4C(m,33)-5C(m,32)-6C(m,31)-7C(m,30)-8C(m,29)-9C(m,28)-10C(m,27)-11C(m,26)-12C(m,25)-13C(m,24)-14C(m,23)-15C(m,22)-16C(m,21)-17C(m,20)-18C(m,19)-19C(m,18)-20C(m,17)-21C(m,16)-22C(m,15)-23C(m,14)-24C(m,13)-25C(m,12)-26C(m,11)-27C(m,10)-28C(m,9)-29C(m,8)-30C(m,7)-31C(m,6)-32C(m,5)-33C(m,4)-34C(m,3)-35C(m,2).",
      "improvement":"D38-D37=C(m,38)-sum_{r=2}^{37} C(m,r). At m=110 the ratio sum/C(m,38)=4578897286629685961020978196/4549616562895989868687929525>1; at m=111 it is 246685203725614759578002022496/251350734221363385485183832525<1. Each ratio C(m,r)/C(m,38), r<38, decreases with m. Thus m=111 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D38,3*2^(m-2)) for m>=111.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(111,116)]}))
if __name__=="__main__":
    main()
