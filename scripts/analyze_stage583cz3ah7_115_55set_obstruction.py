#!/usr/bin/env python3
"""AH.7.115: fifty-fifth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse, json
from functools import lru_cache
from math import comb
from pathlib import Path

K=55
SLOTS=K-1

def C(n,k):
    return comb(n,k) if n>=k>=0 else 0

@lru_cache(maxsize=None)
def prefix(n,kmax):
    return sum(C(n,r) for r in range(2,kmax+1))

def generated_55sets_upper_bound(*counts):
    if len(counts)!=SLOTS or min(counts)<0:
        raise ValueError("require fifty-four nonnegative counts for sizes 2..55")
    q=counts[0]
    a=sum(counts[:-1])
    return counts[-1]+prefix(a,53)+C(q,54)

def missing_levels_lower_bound(m,*counts):
    if len(counts)!=SLOTS or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require fifty-four nonnegative counts with sum<=m and m>=1")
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
    total -= prefix(q,54)
    return total

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<162:
        raise ValueError("AH.7.115 improvement is established only for m>=162")
    return (1<<m)-deficit(55,m)

def singleton_upper_bound(m):
    if m<2:
        raise ValueError("m must be at least 2")
    return 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<162:
        raise ValueError("AH.7.115 universal bound is established only for m>=162")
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
                     "minimum_missing_1_to_55":minimum,"target_D55":target})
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
      "stage":"AH.7.115",
      "fifty_five_set_counting":"A minimal generating subfamily for a 55-set has at most fifty-four members. If it has fifty-four, all generators are pairs sharing the unique remaining point, hence a star. N55 <= g55 + sum_{r=2}^{53} C(a,r) + C(q,54), a=sum(g2,...,g54), q=g2.",
      "deficit":"D55>=C(m,55)-sum_{r=2}^{53}(54-r)C(m,r).",
      "improvement":"D55-D54=C(m,55)-C(m,54)-sum_{r=2}^{53}C(m,r). At m=161, ratio [C(m,54)+sum_{r=2}^{53}C(m,r)]/C(m,55)=231538813436561554565379935816812257985819/230782055868862324785839607749811625870880>1; at m=162 it is 238061168327071488979737885950274358674187/241487113934973489812774292461519427431040<1. Every lower-level binomial ratio decreases with m, so the first improvement is m=162.",
      "universal_bound":"mu <= max(2^m-D55,3*2^(m-2)) for m>=162.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(162,167)]}))
if __name__=="__main__":
    main()
