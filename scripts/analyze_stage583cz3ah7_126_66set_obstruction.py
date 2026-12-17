#!/usr/bin/env python3
"""AH.7.126: sixty-sixth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse, json
from functools import lru_cache
from math import comb
from pathlib import Path

K=66
SLOTS=K-1

def C(n,k):
    return comb(n,k) if n>=k>=0 else 0

@lru_cache(maxsize=None)
def prefix(n,kmax):
    return sum(C(n,r) for r in range(2,kmax+1))

def generated_66sets_upper_bound(*counts):
    if len(counts)!=SLOTS or min(counts)<0:
        raise ValueError("require sixty-five nonnegative counts for sizes 2..66")
    q=counts[0]
    a=sum(counts[:-1])
    return counts[-1]+prefix(a,64)+C(q,65)

def missing_levels_lower_bound(m,*counts):
    if len(counts)!=SLOTS or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require sixty-five nonnegative counts with sum<=m and m>=1")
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
    total -= prefix(q,65)
    return total

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<195:
        raise ValueError("AH.7.126 improvement is established only for m>=195")
    return (1<<m)-deficit(66,m)

def singleton_upper_bound(m):
    if m<2:
        raise ValueError("m must be at least 2")
    return 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<195:
        raise ValueError("AH.7.126 universal bound is established only for m>=195")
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
                     "minimum_missing_1_to_66":minimum,"target_D66":target})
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
      "stage":"AH.7.126",
      "sixty_six_set_counting":"A minimal generating subfamily for a 66-set has at most sixty-five members. If it has sixty-five, all generators are pairs sharing the unique remaining point, hence a star. N66 <= g66 + sum_{r=2}^{64} C(a,r) + C(q,65), a=sum(g2,...,g65), q=g2.",
      "deficit":"D66>=C(m,66)-sum_{r=2}^{64}(64-r)C(m,r).",
      "improvement":"D66-D65=C(m,66)-C(m,65)-sum_{r=2}^{64}C(m,r). At m=194 the ratio is 3390273815337655558823155581395638417928054629942/3382362436319456013130434024974092509602787818319>1, giving difference -148108926599713694913440257767760949757319980394183. At m=195 the ratio is 7440130282684536966730856287939785134918589325616/7532706686246684836627249217699270465642991865935<1, giving difference +1176368360064212982773464958453780097514983079833533. First threshold m=195.",
      "universal_bound":"mu <= max(2^m-D66,3*2^(m-2)) for m>=195.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(195,200)]}))
if __name__=="__main__":
    main()
