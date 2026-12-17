#!/usr/bin/env python3
"""AH.7.144: 84-element obstruction; exact arithmetic and finite regression audit."""
from __future__ import annotations
import argparse, json
from functools import lru_cache
from math import comb
from pathlib import Path

K = 84
SLOTS = K - 1

def C(n: int, k: int) -> int:
    return comb(n, k) if n >= k >= 0 else 0

@lru_cache(maxsize=None)
def prefix(n: int, kmax: int) -> int:
    return sum(C(n, r) for r in range(2, kmax + 1))

def generated_84sets_upper_bound(*counts: int) -> int:
    if len(counts) != SLOTS or min(counts) < 0:
        raise ValueError("require eighty-three nonnegative counts for sizes 2..84")
    q = counts[0]
    a = sum(counts[:-1])
    return counts[-1] + prefix(a, 82) + C(q, 83)

def missing_levels_lower_bound(m: int, *counts: int) -> int:
    if len(counts) != SLOTS or m < 1 or min(counts) < 0 or sum(counts) > m:
        raise ValueError("require eighty-three nonnegative counts with sum<=m and m>=1")
    q = counts[0]
    total = sum(C(m, k) for k in range(1, K + 1))
    total -= q + sum(counts[1:])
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
    total -= C(q, K - 1)  # exact star exception: choose 83 leaves
    return total

def deficit(k: int, m: int) -> int:
    return C(m, k) - sum((k - 1 - r) * C(m, r) for r in range(2, k - 1))

def no_singleton_upper_bound(m: int) -> int:
    if m < 249:
        raise ValueError("AH.7.144 improvement is established only for m>=249")
    return (1 << m) - deficit(84, m)

def singleton_upper_bound(m: int) -> int:
    if m < 2:
        raise ValueError("m must be at least 2")
    return 3 * (1 << (m - 2))

def universal_upper_bound(m: int) -> int:
    if m < 249:
        raise ValueError("AH.7.144 universal bound is established only for m>=249")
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
        rows.append({"m":m,"parameter_vectors":vectors,"minimum_missing_1_to_84":minimum,"target_D84":target})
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
      "stage":"AH.7.144",
      "eighty_four_set_counting":"A minimal generating subfamily for an 84-set has at most 83 members. If it has 83, all generators are pairs sharing the unique remaining point, hence a star. N84 <= g84 + sum_{r=2}^{82} C(a,r) + C(q,83), a=sum(g2,...,g83), q=g2.",
      "deficit":"D84>=C(m,84)-sum_{r=2}^{82}(83-r)C(m,r).",
      "star_exception":"C(q,83), exactly choosing 83 leaves of the star.",
      "improvement":"D84-D83=C(m,84)-C(m,83)-sum_{r=2}^{82}C(m,r). First positive at m=249; negative at m=248.",
      "threshold_ratio":{"m248":"23869897615733279645240214419205098223001132798229166084955523183947/23834414516983147307684932073527706521354519165497823005750462693555","m249":"28737620240004881302534969374917969358459139645920745838786332010/29030103527912557436904385679107779606316312139354601357066379097"},
      "universal_bound":"mu <= max(2^m-D84,3*2^(m-2)) for m>=249.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and finite integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),"parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(249,254)]}))
if __name__=="__main__": main()
