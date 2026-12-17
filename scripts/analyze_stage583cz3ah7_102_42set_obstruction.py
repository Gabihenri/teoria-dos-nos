#!/usr/bin/env python3
"""AH.7.102: forty-second-level obstruction for union semilattices."""
from __future__ import annotations
import argparse, json
from functools import lru_cache
from math import comb
from pathlib import Path

K=42
SLOTS=K-1

def C(n,k):
    return comb(n,k) if n>=k>=0 else 0

@lru_cache(maxsize=None)
def prefix(n,kmax):
    return sum(C(n,r) for r in range(2,kmax+1))

def generated_42sets_upper_bound(*counts):
    """counts g2,...,g42; the 41-generator extremal case is a star."""
    if len(counts)!=SLOTS or min(counts)<0:
        raise ValueError("require forty-one nonnegative counts for sizes 2..42")
    q=counts[0]
    a=sum(counts[:-1])
    return counts[-1]+prefix(a,40)+C(q,41)

def missing_levels_lower_bound(m,*counts):
    """Aggregate missing-set lower bound through level 42."""
    if len(counts)!=SLOTS or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require forty-one nonnegative counts with sum<=m and m>=1")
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
    total -= prefix(q,41)
    return total

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<123:
        raise ValueError("AH.7.102 improvement is established only for m>=123")
    return (1<<m)-deficit(42,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<123:
        raise ValueError("AH.7.102 universal bound is established only for m>=123")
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
                     "minimum_missing_1_to_42":minimum,"target_D42":target})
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
      "stage":"AH.7.102",
      "forty_second_set_counting":"A minimal generating subfamily for a 42-set has at most forty-one members. If it has forty-one, all generators are pairs sharing the unique remaining point, hence a star. N42 <= g42 + sum_{r=2}^{40} C(a,r) + C(q,41), a=sum(g2,...,g41), q=g2.",
      "deficit":"D42>=C(m,42)-C(m,40)-2C(m,39)-3C(m,38)-4C(m,37)-5C(m,36)-6C(m,35)-7C(m,34)-8C(m,33)-9C(m,32)-10C(m,31)-11C(m,30)-12C(m,29)-13C(m,28)-14C(m,27)-15C(m,26)-16C(m,25)-17C(m,24)-18C(m,23)-19C(m,22)-20C(m,21)-21C(m,20)-22C(m,19)-23C(m,18)-24C(m,17)-25C(m,16)-26C(m,15)-27C(m,14)-28C(m,13)-29C(m,12)-30C(m,11)-31C(m,10)-32C(m,9)-33C(m,8)-34C(m,7)-35C(m,6)-36C(m,5)-37C(m,4)-38C(m,3)-39C(m,2).",
      "improvement":"D42-D41=C(m,42)-sum_{r=2}^{41} C(m,r). At m=122 ratio sum/C(m,42)=1471419698678651942983308196570/1463560198251587483361449333121>1; at m=123 ratio=17025882103167566519527046000/17325921973159722681471340243<1. Each C(m,r)/C(m,42), r<42, decreases with m. First improvement m=123.",
      "universal_bound":"mu <= max(2^m-D42,3*2^(m-2)) for m>=123.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(123,128)]}))
if __name__=="__main__":
    main()
