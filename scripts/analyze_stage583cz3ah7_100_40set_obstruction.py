#!/usr/bin/env python3
"""AH.7.100: fortieth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse
import json
from functools import lru_cache
from math import comb
from pathlib import Path

def C(n,k):
    return comb(n,k) if n>=k>=0 else 0

@lru_cache(maxsize=None)
def prefix(n,kmax):
    return sum(C(n,r) for r in range(2,kmax+1))

def generated_40sets_upper_bound(*counts):
    """counts g2,...,g40; the 39-generator extremal case is a star."""
    if len(counts)!=39 or min(counts)<0:
        raise ValueError("require thirty-nine nonnegative counts for sizes 2..40")
    q=counts[0]
    a=sum(counts[:-1])
    return counts[-1]+prefix(a,38)+C(q,39)

def missing_levels_lower_bound(m,*counts):
    """Aggregate missing-set lower bound through level 40."""
    if len(counts)!=39 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require thirty-nine nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    # Sum of all available levels 1..40.
    total=sum(C(m,k) for k in range(1,41))
    # Level 2 has exactly q generated pairs; levels >=3 subtract g_k.
    total -= q + sum(counts[1:])
    # For k>=3, a is the cumulative count g2+...+g{k-1}.
    # Aggregate binomial-prefix terms by intervals of constant a.
    cumulative=0
    start=3
    prefix_term=0
    for idx,g in enumerate(counts[:-1]):  # g2,...,g39
        cumulative += g
        end=idx+4  # next level k where this cumulative value applies
        if end>start:
            prefix_term += sum(prefix(cumulative,k-2) for k in range(start,end))
        start=end
    # The final cumulative count applies to k=40.
    if start<=40:
        prefix_term += sum(prefix(cumulative,k-2) for k in range(start,41))
    total -= prefix_term
    total -= prefix(q,39)
    return total

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<117:
        raise ValueError("AH.7.100 improvement is established only for m>=117")
    return (1<<m)-deficit(40,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<117:
        raise ValueError("AH.7.100 universal bound is established only for m>=117")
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
        # A generator on an m-point ground set cannot have size >m.
        # Enumerate only feasible coordinates g2,...,gm and pad the
        # remaining g_{m+1},...,g40 with zeros. This is exhaustive but
        # removes impossible coordinates that caused a combinatorial blow-up.
        slots=max(1,m-1)
        for total in range(m+1):
            for feasible in weak_compositions_bounded(total,slots):
                counts=feasible+(0,)*(39-slots)
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(40,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_40":minimum,"target_D40":target})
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
      "stage":"AH.7.100",
      "fortieth_set_counting":"A minimal generating subfamily for a 40-set has at most thirty-nine members. If it has thirty-nine, all generators are pairs sharing the unique remaining point, hence a star. N40 <= g40 + sum_{r=2}^{38} C(a,r) + C(q,39), a=sum(g2,...,g39), q=g2.",
      "deficit":"D40>=C(m,40)-C(m,38)-2C(m,37)-3C(m,36)-4C(m,35)-5C(m,34)-6C(m,33)-7C(m,32)-8C(m,31)-9C(m,30)-10C(m,29)-11C(m,28)-12C(m,27)-13C(m,26)-14C(m,25)-15C(m,24)-16C(m,23)-17C(m,22)-18C(m,21)-19C(m,20)-20C(m,19)-21C(m,18)-22C(m,17)-23C(m,16)-24C(m,15)-25C(m,14)-26C(m,13)-27C(m,12)-28C(m,11)-29C(m,10)-30C(m,9)-31C(m,8)-32C(m,7)-33C(m,6)-34C(m,5)-35C(m,4)-36C(m,3)-37C(m,2).",
      "improvement":"D40-D39=C(m,40)-sum_{r=2}^{39} C(m,r). At m=116 ratio sum/C(m,40)=22185422271884467061682510986135/22056032153511627125459714675874>1; at m=117 ratio=5485527583830612213161727499651/5585618532382814661642395275059<1. Each C(m,r)/C(m,40), r<40, decreases with m. First improvement m=117.",
      "universal_bound":"mu <= max(2^m-D40,3*2^(m-2)) for m>=117.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(117,122)]}))
if __name__=="__main__":
    main()
