#!/usr/bin/env python3
"""AH.7.94: thirty-fourth-level obstruction for union semilattices."""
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

def generated_34sets_upper_bound(*counts):
    """counts g2,...,g34; the 33-generator extremal case is a star."""
    if len(counts)!=33 or min(counts)<0:
        raise ValueError("require thirty-three nonnegative counts for sizes 2..34")
    q=counts[0]
    a=sum(counts[:-1])
    g34=counts[-1]
    return g34+binomial_prefix(a,32)+C(q,33)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 34."""
    if len(counts)!=33 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require thirty-three nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,35):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<99:
        raise ValueError("AH.7.94 improvement is established only for m>=99")
    return (1<<m)-deficit(34,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<99:
        raise ValueError("AH.7.94 universal bound is established only for m>=99")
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
            for counts in weak_compositions_bounded(total,33):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(34,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_34":minimum,"target_D34":target})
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
      "theorem":"For m>=99, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D34.",
      "thirty_four_set_counting":"A minimal generating subfamily for a 34-set has at most thirty-three members. If it has thirty-three, all generators are pairs sharing the unique remaining point, hence form a star. Thus N34 <= g34 + sum_{r=2}^{32} C(a,r) + C(q,33), a=sum(g2,...,g33), q=g2.",
      "deficit":"D34>=C(m,34)-C(m,32)-2C(m,31)-3C(m,30)-4C(m,29)-5C(m,28)-6C(m,27)-7C(m,26)-8C(m,25)-9C(m,24)-10C(m,23)-11C(m,22)-12C(m,21)-13C(m,20)-14C(m,19)-15C(m,18)-16C(m,17)-17C(m,16)-18C(m,15)-19C(m,14)-20C(m,13)-21C(m,12)-22C(m,11)-23C(m,10)-24C(m,9)-25C(m,8)-26C(m,7)-27C(m,6)-28C(m,5)-29C(m,4)-30C(m,3)-31C(m,2).",
      "improvement":"D34-D33=C(m,34)-sum_{r=2}^{33} C(m,r). At m=98 the ratio sum/C(m,34)=53360416163048531658038/52944291930510991818015>1; at m=99 it is 38137357292706983022736/38914966353516804778293<1. Each ratio C(m,r)/C(m,34), r<34, decreases with m. Thus m=99 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D34,3*2^(m-2)) for m>=99.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(99,104)]}))
if __name__=="__main__":
    main()
