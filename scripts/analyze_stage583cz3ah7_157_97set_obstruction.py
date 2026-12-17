#!/usr/bin/env python3
"""AH.7.157: 97-element obstruction; exact arithmetic and finite regression audit."""
from __future__ import annotations
import argparse, json
from functools import lru_cache
from math import comb
from pathlib import Path

K = 97
SLOTS = K - 1

def C(n: int, k: int) -> int:
    return comb(n, k) if n >= k >= 0 else 0

@lru_cache(maxsize=None)
def prefix(n: int, kmax: int) -> int:
    return sum(C(n, r) for r in range(2, kmax + 1))

def generated_97sets_upper_bound(*counts: int) -> int:
    if len(counts) != SLOTS or min(counts) < 0:
        raise ValueError("require ninety-six nonnegative counts for sizes 2..97")
    q = counts[0]
    a = sum(counts[:-1])
    return counts[-1] + prefix(a, 95) + C(q, 96)

def missing_levels_lower_bound(m: int, *counts: int) -> int:
    if len(counts) != SLOTS or m < 1 or min(counts) < 0 or sum(counts) > m:
        raise ValueError("require ninety-six nonnegative counts with sum<=m and m>=1")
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
    total -= C(q, K - 1)  # exact star exception: choose 96 leaves
    return total

def deficit(k: int, m: int) -> int:
    return C(m, k) - sum((k - 1 - r) * C(m, r) for r in range(2, k - 1))

def no_singleton_upper_bound(m: int) -> int:
    if m < 288:
        raise ValueError("AH.7.157 improvement is established only for m>=288")
    return (1 << m) - deficit(97, m)

def singleton_upper_bound(m: int) -> int:
    if m < 2:
        raise ValueError("m must be at least 2")
    return 3 * (1 << (m - 2))

def universal_upper_bound(m: int) -> int:
    if m < 288:
        raise ValueError("AH.7.157 universal bound is established only for m>=288")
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
        rows.append({"m":m,"parameter_vectors":vectors,"minimum_missing_1_to_97":minimum,"target_D97":target})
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
      "stage":"AH.7.157",
      "ninety_five_set_counting":"A minimal generating subfamily for a 97-set has at most 96 members. If it has 96, all generators are pairs sharing the unique remaining point, hence a star. N97 <= g97 + sum_{r=2}^{95} C(a,r) + C(q,96), a=sum(g2,...,g96), q=g2.",
      "deficit":"D97>=C(m,97)-sum_{r=2}^{95}(96-r)C(m,r).",
      "star_exception":"C(q,96), exactly choosing 96 leaves of the star.",
      "improvement":"D97-D96=C(m,97)-C(m,96)-sum_{r=2}^{95}C(m,r). Negative at m=285, m=286 and m=287; first positive at m=288.",
      "threshold_ratio":{"m285":"-1424492023831866631333605235730958595856339485019689857172876210944248302489/65224054541726191298750140659146435824306028851235303862092747127503455729500","m286":"-29695505531055818495259363094968207833321611227363995063405841843145035969/2608779749518731656729255328790417543633525522893965024062446776933919074000","m287":"-380451897129999787679425306638668048848186203325061787475038639342813717458/335446168226439175074186030425066274770093199258589988196008575796976106089525","m288":"70025385450162769792427601210937030826027344531538361146550985993959109699/7857144020675198082355762863816933838970108586303983457567262325382330589440"},
      "universal_bound":"mu <= max(2^m-D97,3*2^(m-2)) for m>=288.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and finite integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),"parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(288,293)]}))
if __name__=="__main__": main()
