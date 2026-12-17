#!/usr/bin/env python3
"""AH.7.93: thirty-third-level obstruction for union semilattices."""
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

def generated_33sets_upper_bound(*counts):
    """counts g2,...,g33; the 32-generator extremal case is a star."""
    if len(counts)!=32 or min(counts)<0:
        raise ValueError("require thirty-two nonnegative counts for sizes 2..33")
    q=counts[0]
    a=sum(counts[:-1])
    g33=counts[-1]
    return g33+binomial_prefix(a,31)+C(q,32)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 33."""
    if len(counts)!=32 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require thirty-two nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,34):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<96:
        raise ValueError("AH.7.93 improvement is established only for m>=96")
    return (1<<m)-deficit(33,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<96:
        raise ValueError("AH.7.93 universal bound is established only for m>=96")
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
            for counts in weak_compositions_bounded(total,32):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(33,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_33":minimum,"target_D33":target})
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
      "theorem":"For m>=96, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D33.",
      "thirty_three_set_counting":"A minimal generating subfamily for a 33-set has at most thirty-two members. If it has thirty-two, all generators are pairs sharing the unique remaining point, hence form a star. Thus N33 <= g33 + sum_{r=2}^{31} C(a,r) + C(q,32), a=sum(g2,...,g32), q=g2.",
      "deficit":"D33>=C(m,33)-C(m,31)-2C(m,30)-3C(m,29)-4C(m,28)-5C(m,27)-6C(m,26)-7C(m,25)-8C(m,24)-9C(m,23)-10C(m,22)-11C(m,21)-12C(m,20)-13C(m,19)-14C(m,18)-15C(m,17)-16C(m,16)-17C(m,15)-18C(m,14)-19C(m,13)-20C(m,12)-21C(m,11)-22C(m,10)-23C(m,9)-24C(m,8)-25C(m,7)-26C(m,6)-27C(m,5)-28C(m,4)-29C(m,3)-30C(m,2).",
      "improvement":"D33-D32=C(m,33)-sum_{r=2}^{32} C(m,r). At m=95 the ratio sum/C(m,33)=81097094921179473947423/80430264762520953527793>1; at m=96 it is 11286020808779518914128021/11520677924079191819600064<1. Each ratio C(m,r)/C(m,33), r<33, decreases with m. Thus m=96 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D33,3*2^(m-2)) for m>=96.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(96,101)]}))
if __name__=="__main__":
    main()
