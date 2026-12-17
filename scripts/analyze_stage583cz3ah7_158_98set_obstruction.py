#!/usr/bin/env python3
"""AH.7.158: 98-element obstruction; exact arithmetic and finite regression audit."""
from __future__ import annotations
import argparse, json
from functools import lru_cache
from math import comb
from pathlib import Path

K = 98
SLOTS = K - 1

def C(n: int, k: int) -> int:
    return comb(n, k) if n >= k >= 0 else 0

@lru_cache(maxsize=None)
def prefix(n: int, kmax: int) -> int:
    return sum(C(n, r) for r in range(2, kmax + 1))

def generated_98sets_upper_bound(*counts: int) -> int:
    if len(counts) != SLOTS or min(counts) < 0:
        raise ValueError("require ninety-seven nonnegative counts for sizes 2..98")
    q = counts[0]
    a = sum(counts[:-1])
    return counts[-1] + prefix(a, 96) + C(q, 97)

def missing_levels_lower_bound(m: int, *counts: int) -> int:
    if len(counts) != SLOTS or m < 1 or min(counts) < 0 or sum(counts) > m:
        raise ValueError("require ninety-seven nonnegative counts with sum<=m and m>=1")
    q = counts[0]
    total = sum(C(m, k) for k in range(1, K + 1)) - sum(counts)
    cumulative = 0
    start = 3
    prefix_term = 0
    for idx, g in enumerate(counts[:-1]):
        cumulative += g
        end = idx + 4
        if end > start:
            prefix_term += sum(prefix(cumulative, k - 2) for k in range(start, end))
        start = end
    if start <= K:
        prefix_term += sum(prefix(cumulative, k - 2) for k in range(start, K + 1))
    total -= prefix_term
    total -= C(q, K - 1)  # exact star exception: choose 97 leaves
    return total

def deficit(k: int, m: int) -> int:
    return C(m, k) - sum((k - 1 - r) * C(m, r) for r in range(2, k - 1))

def no_singleton_upper_bound(m: int) -> int:
    if m < 291:
        raise ValueError("AH.7.158 improvement is established only for m>=291")
    return (1 << m) - deficit(98, m)

def singleton_upper_bound(m: int) -> int:
    if m < 2:
        raise ValueError("m must be at least 2")
    return 3 * (1 << (m - 2))

def universal_upper_bound(m: int) -> int:
    if m < 291:
        raise ValueError("AH.7.158 universal bound is established only for m>=291")
    return max(no_singleton_upper_bound(m), singleton_upper_bound(m))

def weak_compositions_bounded(total: int, slots: int, prefix_values=()):
    if slots == 1:
        yield prefix_values + (total,)
        return
    for first in range(total + 1):
        yield from weak_compositions_bounded(total-first, slots-1, prefix_values+(first,))

def audit_parameters(min_m: int=6, max_m: int=7):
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
        rows.append({"m":m,"parameter_vectors":vectors,"minimum_missing_1_to_98":minimum,"target_D98":target})
    return rows

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--min-m",type=int,default=6)
    p.add_argument("--max-m",type=int,default=7)
    args=p.parse_args()
    if not 6<=args.min_m<=args.max_m<=7:
        raise SystemExit("--min-m and --max-m must satisfy 6<=min<=max<=7")
    rows=audit_parameters(args.min_m,args.max_m)
    result={
      "stage":"AH.7.158",
      "ninety_seven_set_counting":"A minimal generating subfamily for a 98-set has at most 97 members. If it has 97, all generators are pairs sharing the unique remaining point, hence a star. N98 <= g98 + sum_{r=2}^{96} C(a,r) + C(q,97), a=sum(g2,...,g97), q=g2.",
      "deficit":"D98>=C(m,98)-sum_{r=2}^{96}(97-r)C(m,r).",
      "star_exception":"C(q,97), exactly choosing 97 leaves of the star.",
      "improvement":"D98-D97=C(m,98)-C(m,97)-sum_{r=2}^{96}C(m,r). Negative at m=288, m=289 and m=290; first positive at m=291.",
      "threshold_ratio":{
        "m288":"-330849309482245295633886830616457552794896562932950590770146071423506736701/15313413346417988099285211295806473094319293265143477963217827593347195332480",
        "m289":"-74541798488636237962459213731322457721402690053677745980106253605003900059/6621996139874023797749778963488376565285261905380378818925816486207383934400",
        "m290":"-47171458828096529120423657333474511543963343346587156906187240955447491629/42408366945776560738089209445340144920181031452373509352870749747086454613220",
        "m291":"363732061823801847533821958370640533478125519122064698810254271069195074816/41174868755055080462263958063686940045559656656243474401132752197918961173575"
      },
      "universal_bound":"mu <= max(2^m-D98,3*2^(m-2)) for m>=291.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and finite integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps({"audited_m":len(rows),"parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(291,296)]}))
if __name__=="__main__": main()
