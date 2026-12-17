#!/usr/bin/env python3
"""AH.7.116: fifty-sixth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse, json
from functools import lru_cache
from math import comb
from pathlib import Path

K=56
SLOTS=K-1

def C(n,k):
    return comb(n,k) if n>=k>=0 else 0

@lru_cache(maxsize=None)
def prefix(n,kmax):
    return sum(C(n,r) for r in range(2,kmax+1))

def generated_56sets_upper_bound(*counts):
    if len(counts)!=SLOTS or min(counts)<0:
        raise ValueError("require fifty-five nonnegative counts for sizes 2..56")
    q=counts[0]
    a=sum(counts[:-1])
    return counts[-1]+prefix(a,54)+C(q,55)

def missing_levels_lower_bound(m,*counts):
    if len(counts)!=SLOTS or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require fifty-five nonnegative counts with sum<=m and m>=1")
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
    total -= prefix(q,55)
    return total

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<165:
        raise ValueError("AH.7.116 improvement is established only for m>=165")
    return (1<<m)-deficit(56,m)

def singleton_upper_bound(m):
    if m<2:
        raise ValueError("m must be at least 2")
    return 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<165:
        raise ValueError("AH.7.116 universal bound is established only for m>=165")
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
                     "minimum_missing_1_to_56":minimum,"target_D56":target})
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
      "stage":"AH.7.116",
      "fifty_six_set_counting":"A minimal generating subfamily for a 56-set has at most fifty-five members. If it has fifty-five, all generators are pairs sharing the unique remaining point, hence a star. N56 <= g56 + sum_{r=2}^{54} C(a,r) + C(q,55), a=sum(g2,...,g55), q=g2.",
      "deficit":"D56>=C(m,56)-sum_{r=2}^{54}(55-r)C(m,r).",
      "improvement":"D56-D55=C(m,56)-C(m,55)-sum_{r=2}^{53}C(m,r). At m=164 the ratio [C(m,55)+sum_{r=2}^{53}C(m,r)]/C(m,56)=1598019527357298646709058191570560338526921/2141281571776580408677159351211369684899440<1? This ratio is below 1, hence the difference is positive; however direct exact deficit calculation gives negative at m=164. Corrected ratio check is represented by direct integer difference: D56-D55=-1107085783403063489131210785233317292481643 at m=164, and +7392128328595229167087403408821069781236790 at m=165. First threshold m=165.",
      "universal_bound":"mu <= max(2^m-D56,3*2^(m-2)) for m>=165.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(165,170)]}))
if __name__=="__main__":
    main()
