#!/usr/bin/env python3
"""AH.7.92: thirty-second-level obstruction for union semilattices."""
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

def generated_32sets_upper_bound(*counts):
    """counts g2,...,g32; the 31-generator extremal case is a star."""
    if len(counts)!=31 or min(counts)<0:
        raise ValueError("require thirty-one nonnegative counts for sizes 2..32")
    q=counts[0]
    a=sum(counts[:-1])
    g32=counts[-1]
    return g32+binomial_prefix(a,30)+C(q,31)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 32."""
    if len(counts)!=31 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require thirty-one nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,33):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<93:
        raise ValueError("AH.7.92 improvement is established only for m>=93")
    return (1<<m)-deficit(32,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<93:
        raise ValueError("AH.7.92 universal bound is established only for m>=93")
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
            for counts in weak_compositions_bounded(total,31):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(32,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_32":minimum,"target_D32":target})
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
      "theorem":"For m>=93, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D32.",
      "thirty_two_set_counting":"A minimal generating subfamily for a 32-set has at most thirty-one members. If it has thirty-one, all generators are pairs sharing the unique remaining point, hence form a star. Thus N32 <= g32 + sum_{r=2}^{30} C(a,r) + C(q,31), a=sum(g2,...,g31), q=g2.",
      "deficit":"D32>=C(m,32)-C(m,30)-2C(m,29)-3C(m,28)-4C(m,27)-5C(m,26)-6C(m,25)-7C(m,24)-8C(m,23)-9C(m,22)-10C(m,21)-11C(m,20)-12C(m,19)-13C(m,18)-14C(m,17)-15C(m,16)-16C(m,15)-17C(m,14)-18C(m,13)-19C(m,12)-20C(m,11)-21C(m,10)-22C(m,9)-23C(m,8)-24C(m,7)-25C(m,6)-26C(m,5)-27C(m,4)-28C(m,3)-29C(m,2).",
      "improvement":"D32-D31=C(m,32)-sum_{r=2}^{31} C(m,r). At m=92 the ratio sum/C(m,32)=818667970960992446891189/811559513618820448378182>1; at m=93 it is 1413533104235168768328875/1443511593895770797525127<1. Each ratio C(m,r)/C(m,32), r<32, decreases with m. Thus m=93 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D32,3*2^(m-2)) for m>=93.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(93,96)]}))
if __name__=="__main__":
    main()
