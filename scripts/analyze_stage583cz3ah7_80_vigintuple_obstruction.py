#!/usr/bin/env python3
"""AH.7.80: twentieth-level obstruction for union semilattices."""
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

def generated_20sets_upper_bound(*counts):
    """counts g2,...,g20; the 19-generator case is a star."""
    if len(counts)!=19 or min(counts)<0:
        raise ValueError("require nineteen nonnegative counts for sizes 2..20")
    q=counts[0]
    a=sum(counts[:-1])
    g20=counts[-1]
    return g20+binomial_prefix(a,18)+C(q,19)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 20."""
    if len(counts)!=19 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require nineteen nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,21):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,20)-C(m,18)-2*C(m,17)-3*C(m,16)-4*C(m,15)
            -5*C(m,14)-6*C(m,13)-7*C(m,12)-8*C(m,11)
            -9*C(m,10)-10*C(m,9)-11*C(m,8)-12*C(m,7)
            -13*C(m,6)-14*C(m,5)-15*C(m,4)-16*C(m,3)
            -17*C(m,2))

def previous_deficit(m):
    return (C(m,19)-C(m,17)-2*C(m,16)-3*C(m,15)-4*C(m,14)
            -5*C(m,13)-6*C(m,12)-7*C(m,11)-8*C(m,10)
            -9*C(m,9)-10*C(m,8)-11*C(m,7)-12*C(m,6)
            -13*C(m,5)-14*C(m,4)-15*C(m,3)-16*C(m,2))

def no_singleton_upper_bound(m):
    if m<57:
        raise ValueError("AH.7.80 improvement is established only for m>=57")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<57:
        raise ValueError("AH.7.80 universal bound is established only for m>=57")
    return max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def weak_compositions_bounded(total,slots,prefix=()):
    if slots==1:
        yield prefix+(total,)
        return
    for first in range(total+1):
        yield from weak_compositions_bounded(total-first,slots-1,prefix+(first,))

def audit_parameters(min_m=6,max_m=7):
    rows=[]
    for m in range(min_m,max_m+1):
        minimum=None
        vectors=0
        for total in range(m+1):
            for counts in weak_compositions_bounded(total,19):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_20":minimum,"target_D20":target})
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
      "theorem":"For m>=57, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,20)+C(m,18)+2C(m,17)+3C(m,16)+4C(m,15)+5C(m,14)+6C(m,13)+7C(m,12)+8C(m,11)+9C(m,10)+10C(m,9)+11C(m,8)+12C(m,7)+13C(m,6)+14C(m,5)+15C(m,4)+16C(m,3)+17C(m,2).",
      "twenty_set_counting":"A minimal generating subfamily for a 20-set has at most nineteen members. If it has nineteen, all nineteen generators are pairs sharing the unique remaining point, hence form a star. Thus N20 <= g20 + sum_{r=2}^{18} C(a,r) + C(q,19), a=sum(g2,...,g19).",
      "deficit":"D20>=C(m,20)-C(m,18)-2C(m,17)-3C(m,16)-4C(m,15)-5C(m,14)-6C(m,13)-7C(m,12)-8C(m,11)-9C(m,10)-10C(m,9)-11C(m,8)-12C(m,7)-13C(m,6)-14C(m,5)-15C(m,4)-16C(m,3)-17C(m,2).",
      "improvement":"D20-D19=C(m,20)-sum_{r=2}^{19}C(m,r). At m=56 the ratio sum/C(m,20)=400665253368671/392806781081715>1; at m=57 it is 117800503392694/121026954171123<1. Each ratio C(m,r)/C(m,20), r<20, decreases with m. Thus m=57 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D20,3*2^(m-2)) for m>=57.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(57,62)]}))
if __name__=="__main__":
    main()
