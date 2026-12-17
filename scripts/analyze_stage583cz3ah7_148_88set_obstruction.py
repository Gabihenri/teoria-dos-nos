#!/usr/bin/env python3
"""AH.7.148: 88-element obstruction; exact arithmetic and finite regression audit."""
from __future__ import annotations
import argparse, json
from functools import lru_cache
from math import comb
from pathlib import Path

K = 88
SLOTS = K - 1

def C(n: int, k: int) -> int:
    return comb(n, k) if n >= k >= 0 else 0

@lru_cache(maxsize=None)
def prefix(n: int, kmax: int) -> int:
    return sum(C(n, r) for r in range(2, kmax + 1))

def generated_88sets_upper_bound(*counts: int) -> int:
    if len(counts) != SLOTS or min(counts) < 0:
        raise ValueError("require eighty-seven nonnegative counts for sizes 2..88")
    q = counts[0]
    a = sum(counts[:-1])
    return counts[-1] + prefix(a, 86) + C(q, 87)

def missing_levels_lower_bound(m: int, *counts: int) -> int:
    if len(counts) != SLOTS or m < 1 or min(counts) < 0 or sum(counts) > m:
        raise ValueError("require eighty-seven nonnegative counts with sum<=m and m>=1")
    q = counts[0]
    total = sum(C(m, k) for k in range(1, K + 1))
    total -= sum(counts)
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
    total -= C(q, K - 1)  # exact star exception: choose 87 leaves
    return total

def deficit(k: int, m: int) -> int:
    return C(m, k) - sum((k - 1 - r) * C(m, r) for r in range(2, k - 1))

def no_singleton_upper_bound(m: int) -> int:
    if m < 261:
        raise ValueError("AH.7.148 improvement is established only for m>=261")
    return (1 << m) - deficit(88, m)

def singleton_upper_bound(m: int) -> int:
    if m < 2:
        raise ValueError("m must be at least 2")
    return 3 * (1 << (m - 2))

def universal_upper_bound(m: int) -> int:
    if m < 261:
        raise ValueError("AH.7.148 universal bound is established only for m>=261")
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
        minimum=None; vectors=0; slots=max(1,m-1)
        for total in range(m+1):
            for feasible in weak_compositions_bounded(total,slots):
                counts=feasible+(0,)*(SLOTS-slots)
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(K,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,"minimum_missing_1_to_88":minimum,"target_D88":target})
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
      "stage":"AH.7.148",
      "eighty_eight_set_counting":"A minimal generating subfamily for an 88-set has at most 87 members. If it has 87, all generators are pairs sharing the unique remaining point, hence a star. N88 <= g88 + sum_{r=2}^{86} C(a,r) + C(q,87), a=sum(g2,...,g87), q=g2.",
      "deficit":"D88>=C(m,88)-sum_{r=2}^{86}(87-r)C(m,r).",
      "star_exception":"C(q,87), exactly choosing 87 leaves of the star.",
      "improvement":"D88-D87=C(m,88)-C(m,87)-sum_{r=2}^{86}C(m,r). First positive at m=261; negative at m=260.",
      "threshold_ratio":{"m260":"385948414806030870308252875420068135911183052154197143698485687012913/385422829244925333992347417117598679065333367102955097745983273892000","m261":"24089457206052645650835799103504544998215337124097623258791338555488431/24325081856131313636967891756060700447253424096610492686355597549074000"},
      "universal_bound":"mu <= max(2^m-D88,3*2^(m-2)) for m>=261.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and finite integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),"parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(261,266)]}))
if __name__=="__main__": main()
