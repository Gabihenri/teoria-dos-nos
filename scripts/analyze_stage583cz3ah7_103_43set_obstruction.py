#!/usr/bin/env python3
"""AH.7.103: forty-third-level obstruction for union semilattices."""
from __future__ import annotations
import argparse, json
from functools import lru_cache
from math import comb
from pathlib import Path

K=43
SLOTS=K-1

def C(n,k):
    return comb(n,k) if n>=k>=0 else 0

@lru_cache(maxsize=None)
def prefix(n,kmax):
    return sum(C(n,r) for r in range(2,kmax+1))

def generated_43sets_upper_bound(*counts):
    """counts g2,...,g43; the 42-generator extremal case is a star."""
    if len(counts)!=SLOTS or min(counts)<0:
        raise ValueError("require forty-two nonnegative counts for sizes 2..43")
    q=counts[0]
    a=sum(counts[:-1])
    return counts[-1]+prefix(a,41)+C(q,42)

def missing_levels_lower_bound(m,*counts):
    """Aggregate missing-set lower bound through level 43."""
    if len(counts)!=SLOTS or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require forty-two nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    total=sum(C(m,k) for k in range(1,K+1))
    total -= q+sum(counts[1:])
    cumulative=0
    start=3
    prefix_term=0
    for idx,g in enumerate(counts[:-1]):
        cumulative += g
        end=idx+4
        if end>start:
            prefix_term += sum(prefix(cumulative,k-2) for k in range(start,end))
        start=end
    if start<=K:
        prefix_term += sum(prefix(cumulative,k-2) for k in range(start,K+1))
    total -= prefix_term
    total -= prefix(q,42)
    return total

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<126:
        raise ValueError("AH.7.103 improvement is established only for m>=126")
    return (1<<m)-deficit(43,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<126:
        raise ValueError("AH.7.103 universal bound is established only for m>=126")
    return max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def weak_compositions_bounded(total,slots,prefix_values=()):
    if slots==1:
        yield prefix_values+(total,)
        return
    for first in range(total+1):
        yield from weak_compositions_bounded(total-first,slots-1,prefix_values+(first,))

def audit_parameters(min_m=6,max_m=7):
    rows=[]
    for m in range(min_m,max_m+1):
        minimum=None
        vectors=0
        slots=max(1,m-1)
        for total in range(m+1):
            for feasible in weak_compositions_bounded(total,slots):
                counts=feasible+(0,)*(SLOTS-slots)
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(K,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_43":minimum,"target_D43":target})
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
      "stage":"AH.7.103",
      "forty_third_set_counting":"A minimal generating subfamily for a 43-set has at most forty-two members. If it has forty-two, all generators are pairs sharing the unique remaining point, hence a star. N43 <= g43 + sum_{r=2}^{41} C(a,r) + C(q,42), a=sum(g2,...,g42), q=g2.",
      "deficit":"D43>=C(m,43)-C(m,41)-2C(m,40)-3C(m,39)-4C(m,38)-5C(m,37)-6C(m,36)-7C(m,35)-8C(m,34)-9C(m,33)-10C(m,32)-11C(m,31)-12C(m,30)-13C(m,29)-14C(m,28)-15C(m,27)-16C(m,26)-17C(m,25)-18C(m,24)-19C(m,23)-20C(m,22)-21C(m,21)-22C(m,20)-23C(m,19)-24C(m,18)-25C(m,17)-26C(m,16)-27C(m,15)-28C(m,14)-29C(m,13)-30C(m,12)-31C(m,11)-32C(m,10)-33C(m,9)-34C(m,8)-35C(m,7)-36C(m,6)-37C(m,5)-38C(m,4)-39C(m,3)-40C(m,2).",
      "improvement":"D43-D42=C(m,43)-sum_{r=2}^{42} C(m,r). At m=125 ratio sum/C(m,43)=59901658349738636619578985416573/59595011517953314621802340416275>1; at m=126 ratio=652144479507074961054126267901729/663443260754082683259582681260700<1. Each C(m,r)/C(m,43), r<43, decreases with m. First improvement m=126.",
      "universal_bound":"mu <= max(2^m-D43,3*2^(m-2)) for m>=126.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(126,131)]}))
if __name__=="__main__":
    main()
