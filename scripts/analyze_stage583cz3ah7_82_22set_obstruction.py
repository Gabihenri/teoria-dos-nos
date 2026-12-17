#!/usr/bin/env python3
"""AH.7.82: twenty-second-level obstruction for union semilattices."""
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

def generated_22sets_upper_bound(*counts):
    """counts g2,...,g22; the 21-generator case is a star."""
    if len(counts)!=21 or min(counts)<0:
        raise ValueError("require twenty-one nonnegative counts for sizes 2..22")
    q=counts[0]
    a=sum(counts[:-1])
    g22=counts[-1]
    return g22+binomial_prefix(a,20)+C(q,21)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 22."""
    if len(counts)!=21 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require twenty-one nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,23):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,22)-C(m,20)-2*C(m,19)-3*C(m,18)-4*C(m,17)
            -5*C(m,16)-6*C(m,15)-7*C(m,14)-8*C(m,13)
            -9*C(m,12)-10*C(m,11)-11*C(m,10)-12*C(m,9)
            -13*C(m,8)-14*C(m,7)-15*C(m,6)-16*C(m,5)
            -17*C(m,4)-18*C(m,3)-19*C(m,2))

def previous_deficit(m):
    return (C(m,21)-C(m,19)-2*C(m,18)-3*C(m,17)-4*C(m,16)
            -5*C(m,15)-6*C(m,14)-7*C(m,13)-8*C(m,12)
            -9*C(m,11)-10*C(m,10)-11*C(m,9)-12*C(m,8)
            -13*C(m,7)-14*C(m,6)-15*C(m,5)-16*C(m,4)
            -17*C(m,3)-18*C(m,2))

def no_singleton_upper_bound(m):
    if m<63:
        raise ValueError("AH.7.82 improvement is established only for m>=63")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<63:
        raise ValueError("AH.7.82 universal bound is established only for m>=63")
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
            for counts in weak_compositions_bounded(total,21):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_22":minimum,"target_D22":target})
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
      "theorem":"For m>=63, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D22.",
      "twenty_two_set_counting":"A minimal generating subfamily for a 22-set has at most twenty-one members. If it has twenty-one, all twenty-one generators are pairs sharing the unique remaining point, hence form a star. Thus N22 <= g22 + sum_{r=2}^{20} C(a,r) + C(q,21), a=sum(g2,...,g21), q=g2.",
      "deficit":"D22>=C(m,22)-C(m,20)-2C(m,19)-3C(m,18)-4C(m,17)-5C(m,16)-6C(m,15)-7C(m,14)-8C(m,13)-9C(m,12)-10C(m,11)-11C(m,10)-12C(m,9)-13C(m,8)-14C(m,7)-15C(m,6)-16C(m,5)-17C(m,4)-18C(m,3)-19C(m,2).",
      "improvement":"D22-D21=C(m,22)-sum_{r=2}^{21}C(m,r). At m=62 the ratio sum/C(m,22)=18454159105678/18146513012145>1; at m=63 it is 1675875690752/1719821685015<1. Each ratio C(m,r)/C(m,22), r<22, decreases with m. Thus m=63 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D22,3*2^(m-2)) for m>=63.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(63,68)]}))
if __name__=="__main__":
    main()
