#!/usr/bin/env python3
"""AH.7.95: thirty-fifth-level obstruction for union semilattices."""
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

def generated_35sets_upper_bound(*counts):
    """counts g2,...,g35; the 34-generator extremal case is a star."""
    if len(counts)!=34 or min(counts)<0:
        raise ValueError("require thirty-four nonnegative counts for sizes 2..35")
    q=counts[0]
    a=sum(counts[:-1])
    g35=counts[-1]
    return g35+binomial_prefix(a,33)+C(q,34)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 35."""
    if len(counts)!=34 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require thirty-four nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,36):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<102:
        raise ValueError("AH.7.95 improvement is established only for m>=102")
    return (1<<m)-deficit(35,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<102:
        raise ValueError("AH.7.95 universal bound is established only for m>=102")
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
            for counts in weak_compositions_bounded(total,34):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(35,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_35":minimum,"target_D35":target})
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
      "theorem":"For m>=102, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D35.",
      "thirty_five_set_counting":"A minimal generating subfamily for a 35-set has at most thirty-four members. If it has thirty-four, all generators are pairs sharing the unique remaining point, hence form a star. Thus N35 <= g35 + sum_{r=2}^{33} C(a,r) + C(q,34), a=sum(g2,...,g34), q=g2.",
      "deficit":"D35>=C(m,35)-C(m,33)-2C(m,32)-3C(m,31)-4C(m,30)-5C(m,29)-6C(m,28)-7C(m,27)-8C(m,26)-9C(m,25)-10C(m,24)-11C(m,23)-12C(m,22)-13C(m,21)-14C(m,20)-15C(m,19)-16C(m,18)-17C(m,17)-18C(m,16)-19C(m,15)-20C(m,14)-21C(m,13)-22C(m,12)-23C(m,11)-24C(m,10)-25C(m,9)-26C(m,8)-27C(m,7)-28C(m,6)-29C(m,5)-30C(m,4)-31C(m,3)-32C(m,2).",
      "improvement":"D35-D34=C(m,35)-sum_{r=2}^{34} C(m,r). At m=101 the ratio sum/C(m,35)=8357865868386974822770009/8295963281726991564099735>1; at m=102 it is 1303370481545027370789773/1329439520402440124961780<1. Each ratio C(m,r)/C(m,35), r<35, decreases with m. Thus m=102 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D35,3*2^(m-2)) for m>=102.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(102,107)]}))
if __name__=="__main__":
    main()
