#!/usr/bin/env python3
"""AH.7.81: twenty-first-level obstruction for union semilattices."""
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

def generated_21sets_upper_bound(*counts):
    """counts g2,...,g21; the 20-generator case is a star."""
    if len(counts)!=20 or min(counts)<0:
        raise ValueError("require twenty nonnegative counts for sizes 2..21")
    q=counts[0]
    a=sum(counts[:-1])
    g21=counts[-1]
    return g21+binomial_prefix(a,19)+C(q,20)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 21."""
    if len(counts)!=20 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require twenty nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,22):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,21)-C(m,19)-2*C(m,18)-3*C(m,17)-4*C(m,16)
            -5*C(m,15)-6*C(m,14)-7*C(m,13)-8*C(m,12)
            -9*C(m,11)-10*C(m,10)-11*C(m,9)-12*C(m,8)
            -13*C(m,7)-14*C(m,6)-15*C(m,5)-16*C(m,4)
            -17*C(m,3)-18*C(m,2))

def previous_deficit(m):
    return (C(m,20)-C(m,18)-2*C(m,17)-3*C(m,16)-4*C(m,15)
            -5*C(m,14)-6*C(m,13)-7*C(m,12)-8*C(m,11)
            -9*C(m,10)-10*C(m,9)-11*C(m,8)-12*C(m,7)
            -13*C(m,6)-14*C(m,5)-15*C(m,4)-16*C(m,3)
            -17*C(m,2))

def no_singleton_upper_bound(m):
    if m<60:
        raise ValueError("AH.7.81 improvement is established only for m>=60")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<60:
        raise ValueError("AH.7.81 universal bound is established only for m>=60")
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
            for counts in weak_compositions_bounded(total,20):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_21":minimum,"target_D21":target})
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
      "theorem":"For m>=60, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D21.",
      "twenty_one_set_counting":"A minimal generating subfamily for a 21-set has at most twenty members. If it has twenty, all twenty generators are pairs sharing the unique remaining point, hence form a star. Thus N21 <= g21 + sum_{r=2}^{19} C(a,r) + C(q,20), a=sum(g2,...,g20), q=g2.",
      "deficit":"D21>=C(m,21)-C(m,19)-2C(m,18)-3C(m,17)-4C(m,16)-5C(m,15)-6C(m,14)-7C(m,13)-8C(m,12)-9C(m,11)-10C(m,10)-11C(m,9)-12C(m,8)-13C(m,7)-14C(m,6)-15C(m,5)-16C(m,4)-17C(m,3)-18C(m,2).",
      "improvement":"D21-D20=C(m,21)-sum_{r=2}^{20}C(m,r). At m=59 the ratio sum/C(m,21)=1544507804821/1516628498385>1; at m=60 it is 934733551187/959786720200<1. Each ratio C(m,r)/C(m,21), r<21, decreases with m. Thus m=60 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D21,3*2^(m-2)) for m>=60.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(60,65)]}))
if __name__=="__main__":
    main()
