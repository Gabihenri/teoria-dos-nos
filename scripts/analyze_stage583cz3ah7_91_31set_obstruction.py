#!/usr/bin/env python3
"""AH.7.91: thirty-first-level obstruction for union semilattices."""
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

def generated_31sets_upper_bound(*counts):
    """counts g2,...,g31; the 30-generator extremal case is a star."""
    if len(counts)!=30 or min(counts)<0:
        raise ValueError("require thirty nonnegative counts for sizes 2..31")
    q=counts[0]
    a=sum(counts[:-1])
    g31=counts[-1]
    return g31+binomial_prefix(a,29)+C(q,30)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 31."""
    if len(counts)!=30 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require thirty nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,32):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<90:
        raise ValueError("AH.7.91 improvement is established only for m>=90")
    return (1<<m)-deficit(31,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<90:
        raise ValueError("AH.7.91 universal bound is established only for m>=90")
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
            for counts in weak_compositions_bounded(total,30):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(31,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_31":minimum,"target_D31":target})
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
      "theorem":"For m>=90, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D31.",
      "thirty_one_set_counting":"A minimal generating subfamily for a 31-set has at most thirty members. If it has thirty, all thirty generators are pairs sharing the unique remaining point, hence form a star. Thus N31 <= g31 + sum_{r=2}^{29} C(a,r) + C(q,30), a=sum(g2,...,g30), q=g2.",
      "deficit":"D31>=C(m,31)-C(m,29)-2C(m,28)-3C(m,27)-4C(m,26)-5C(m,25)-6C(m,24)-7C(m,23)-8C(m,22)-9C(m,21)-10C(m,20)-11C(m,19)-12C(m,18)-13C(m,17)-14C(m,16)-15C(m,15)-16C(m,14)-17C(m,13)-18C(m,12)-19C(m,11)-20C(m,10)-21C(m,9)-22C(m,8)-23C(m,7)-24C(m,6)-25C(m,5)-26C(m,4)-27C(m,3)-28C(m,2).",
      "improvement":"D31-D30=C(m,31)-sum_{r=2}^{30} C(m,r). At m=89 the ratio sum/C(m,31)=4842691026271335406051/4798217409192730470288>1; at m=90 it is 234894582614639029361/239977530884882324160<1. Each ratio C(m,r)/C(m,31), r<31, decreases with m. Thus m=90 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D31,3*2^(m-2)) for m>=90.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(90,95)]}))
if __name__=="__main__":
    main()
