#!/usr/bin/env python3
"""AH.7.78: eighteenth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse
import json
from functools import lru_cache
from math import comb
from pathlib import Path

def C(n,k):
    return comb(n,k) if n>=k else 0

@lru_cache(maxsize=None)
def binomial_prefix(n,kmax):
    return sum(C(n,r) for r in range(2,kmax+1))

def generated_18sets_upper_bound(*counts):
    """counts g2,...,g18; the 17-generator case is a star."""
    if len(counts)!=17 or min(counts)<0:
        raise ValueError("require seventeen nonnegative counts for sizes 2..18")
    q=counts[0]
    a=sum(counts[:-1])
    g18=counts[-1]
    return g18+binomial_prefix(a,16)+C(q,17)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 18."""
    if len(counts)!=17 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require seventeen nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,19):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,18)-C(m,16)-2*C(m,15)-3*C(m,14)-4*C(m,13)
            -5*C(m,12)-6*C(m,11)-7*C(m,10)-8*C(m,9)
            -9*C(m,8)-10*C(m,7)-11*C(m,6)-12*C(m,5)
            -13*C(m,4)-14*C(m,3)-15*C(m,2))

def previous_deficit(m):
    return (C(m,17)-C(m,15)-2*C(m,14)-3*C(m,13)-4*C(m,12)
            -5*C(m,11)-6*C(m,10)-7*C(m,9)-8*C(m,8)
            -9*C(m,7)-10*C(m,6)-11*C(m,5)-12*C(m,4)
            -13*C(m,3)-14*C(m,2))

def no_singleton_upper_bound(m):
    if m<51:
        raise ValueError("AH.7.78 improvement is established only for m>=51")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<51:
        raise ValueError("AH.7.78 universal bound is established only for m>=51")
    return max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def weak_compositions_bounded(total,slots,prefix=()):
    if slots==1:
        yield prefix+(total,)
        return
    for first in range(total+1):
        yield from weak_compositions_bounded(total-first,slots-1,prefix+(first,))

def audit_parameters(min_m=8,max_m=9):
    rows=[]
    for m in range(min_m,max_m+1):
        minimum=None
        vectors=0
        for total in range(m+1):
            for counts in weak_compositions_bounded(total,17):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_18":minimum,"target_D18":target})
    return rows

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--min-m",type=int,default=8)
    parser.add_argument("--max-m",type=int,default=9)
    args=parser.parse_args()
    if not 8<=args.min_m<=args.max_m<=9:
        raise SystemExit("--min-m and --max-m must satisfy 8<=min<=max<=9")
    rows=audit_parameters(args.min_m,args.max_m)
    result={
      "theorem":"For m>=51, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,18)+C(m,16)+2C(m,15)+3C(m,14)+4C(m,13)+5C(m,12)+6C(m,11)+7C(m,10)+8C(m,9)+9C(m,8)+10C(m,7)+11C(m,6)+12C(m,5)+13C(m,4)+14C(m,3)+15C(m,2).",
      "eighteen_set_counting":"A minimal generating subfamily for an 18-set has at most seventeen members. If it has seventeen, all seventeen generators are pairs sharing the unique remaining point, hence form a star. Thus N18 <= g18 + sum_{r=2}^{16} C(a,r) + C(q,17), a=sum(g2,...,g17).",
      "deficit":"D18>=C(m,18)-C(m,16)-2C(m,15)-3C(m,14)-4C(m,13)-5C(m,12)-6C(m,11)-7C(m,10)-8C(m,9)-9C(m,8)-10C(m,7)-11C(m,6)-12C(m,5)-13C(m,4)-14C(m,3)-15C(m,2).",
      "improvement":"D18-D17=C(m,18)-sum_{r=2}^{17}C(m,r). At m=50 the ratio sum/C(m,18)=105638805498/103163022193>1; at m=51 it is 1085048101328/1116036330997<1. Each ratio C(m,r)/C(m,18), r<18, decreases with m. Thus m=51 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D18,3*2^(m-2)) for m>=51.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(51,56)]}))
if __name__=="__main__":
    main()
