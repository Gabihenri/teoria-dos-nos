#!/usr/bin/env python3
"""AH.7.156: 96-element obstruction; exact arithmetic and finite regression audit."""
from __future__ import annotations
import argparse, json
from functools import lru_cache
from math import comb
from pathlib import Path

K = 96
SLOTS = K - 1

def C(n: int, k: int) -> int:
    return comb(n, k) if n >= k >= 0 else 0

@lru_cache(maxsize=None)
def prefix(n: int, kmax: int) -> int:
    return sum(C(n, r) for r in range(2, kmax + 1))

def generated_96sets_upper_bound(*counts: int) -> int:
    if len(counts) != SLOTS or min(counts) < 0:
        raise ValueError("require ninety-five nonnegative counts for sizes 2..96")
    q = counts[0]
    a = sum(counts[:-1])
    return counts[-1] + prefix(a, 94) + C(q, 95)

def missing_levels_lower_bound(m: int, *counts: int) -> int:
    if len(counts) != SLOTS or m < 1 or min(counts) < 0 or sum(counts) > m:
        raise ValueError("require ninety-five nonnegative counts with sum<=m and m>=1")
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
    total -= C(q, K - 1)  # exact star exception: choose 95 leaves
    return total

def deficit(k: int, m: int) -> int:
    return C(m, k) - sum((k - 1 - r) * C(m, r) for r in range(2, k - 1))

def no_singleton_upper_bound(m: int) -> int:
    if m < 285:
        raise ValueError("AH.7.156 improvement is established only for m>=285")
    return (1 << m) - deficit(96, m)

def singleton_upper_bound(m: int) -> int:
    if m < 2:
        raise ValueError("m must be at least 2")
    return 3 * (1 << (m - 2))

def universal_upper_bound(m: int) -> int:
    if m < 285:
        raise ValueError("AH.7.156 universal bound is established only for m>=285")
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
        rows.append({"m":m,"parameter_vectors":vectors,"minimum_missing_1_to_96":minimum,"target_D96":target})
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
      "stage":"AH.7.156",
      "ninety_five_set_counting":"A minimal generating subfamily for a 96-set has at most 95 members. If it has 95, all generators are pairs sharing the unique remaining point, hence a star. N96 <= g96 + sum_{r=2}^{94} C(a,r) + C(q,95), a=sum(g2,...,g95), q=g2.",
      "deficit":"D96>=C(m,96)-sum_{r=2}^{94}(95-r)C(m,r).",
      "star_exception":"C(q,94), exactly choosing 95 leaves of the star.",
      "improvement":"D96-D95=C(m,96)-C(m,95)-sum_{r=2}^{94}C(m,r). Negative at m=282, m=283 and m=284; first positive at m=285.",
      "threshold_ratio":{"m282":"-259129454479550076305198047710273061595781632509630197001604759013925921/11735988156604783838756145161446792100498581864248975562737726836292142200","m283":"-11255152624657825890268807613492306532097145640548508807438632771351431/977692656659404412942716252485999344151910700245340394781358186812805550","m284":"-1633167142465111638933604042601218323215984391653314426823124867482614673/1411954611987526253891485284122121095396916823188355843322967410385233819400","m285":"903036193720764494788877995913984198487015580753256131822065583635783325033/100424337945197469142520057840273083729487060294759118644809467799489447710500"},
      "universal_bound":"mu <= max(2^m-D96,3*2^(m-2)) for m>=285.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and finite integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),"parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(285,290)]}))
if __name__=="__main__": main()
