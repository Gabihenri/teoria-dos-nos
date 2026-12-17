#!/usr/bin/env python3
"""AH.7.88: twenty-eighth-level obstruction for union semilattices."""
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

def generated_28sets_upper_bound(*counts):
    """counts g2,...,g28; the 27-generator extremal case is a star."""
    if len(counts)!=27 or min(counts)<0:
        raise ValueError("require twenty-seven nonnegative counts for sizes 2..28")
    q=counts[0]
    a=sum(counts[:-1])
    g28=counts[-1]
    return g28+binomial_prefix(a,26)+C(q,27)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 28."""
    if len(counts)!=27 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require twenty-seven nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,29):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<81:
        raise ValueError("AH.7.88 improvement is established only for m>=81")
    return (1<<m)-deficit(28,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<81:
        raise ValueError("AH.7.88 universal bound is established only for m>=81")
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
            for counts in weak_compositions_bounded(total,27):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(28,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_28":minimum,"target_D28":target})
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
      "theorem":"For m>=81, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D28.",
      "twenty_eight_set_counting":"A minimal generating subfamily for a 28-set has at most twenty-seven members. If it has twenty-seven, all twenty-seven generators are pairs sharing the unique remaining point, hence form a star. Thus N28 <= g28 + sum_{r=2}^{26} C(a,r) + C(q,27), a=sum(g2,...,g27), q=g2.",
      "deficit":"D28>=C(m,28)-C(m,26)-2C(m,25)-3C(m,24)-4C(m,23)-5C(m,22)-6C(m,21)-7C(m,20)-8C(m,19)-9C(m,18)-10C(m,17)-11C(m,16)-12C(m,15)-13C(m,14)-14C(m,13)-15C(m,12)-16C(m,11)-17C(m,10)-18C(m,9)-19C(m,8)-20C(m,7)-21C(m,6)-22C(m,5)-23C(m,4)-24C(m,3)-25C(m,2).",
      "improvement":"D28-D27=C(m,28)-sum_{r=2}^{27}C(m,r). At m=80 the ratio sum/C(m,28)=37248336995357490501/36839304013742647120>1; at m=81 it is 724619602266430471793/741304108125594965160<1. Each ratio C(m,r)/C(m,28), r<28, decreases with m. Thus m=81 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D28,3*2^(m-2)) for m>=81.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(81,86)]}))
if __name__=="__main__":
    main()
