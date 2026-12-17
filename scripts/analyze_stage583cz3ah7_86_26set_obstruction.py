#!/usr/bin/env python3
"""AH.7.86: twenty-sixth-level obstruction for union semilattices."""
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

def generated_26sets_upper_bound(*counts):
    """counts g2,...,g26; the 25-generator case is a star."""
    if len(counts)!=25 or min(counts)<0:
        raise ValueError("require twenty-five nonnegative counts for sizes 2..26")
    q=counts[0]
    a=sum(counts[:-1])
    g26=counts[-1]
    return g26+binomial_prefix(a,24)+C(q,25)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 26."""
    if len(counts)!=25 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require twenty-five nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,27):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,26)-C(m,24)-2*C(m,23)-3*C(m,22)-4*C(m,21)
            -5*C(m,20)-6*C(m,19)-7*C(m,18)-8*C(m,17)
            -9*C(m,16)-10*C(m,15)-11*C(m,14)-12*C(m,13)
            -13*C(m,12)-14*C(m,11)-15*C(m,10)-16*C(m,9)
            -17*C(m,8)-18*C(m,7)-19*C(m,6)-20*C(m,5)
            -21*C(m,4)-22*C(m,3)-23*C(m,2))

def previous_deficit(m):
    return (C(m,25)-C(m,23)-2*C(m,22)-3*C(m,21)-4*C(m,20)
            -5*C(m,19)-6*C(m,18)-7*C(m,17)-8*C(m,16)
            -9*C(m,15)-10*C(m,14)-11*C(m,13)-12*C(m,12)
            -13*C(m,11)-14*C(m,10)-15*C(m,9)-16*C(m,8)
            -17*C(m,7)-18*C(m,6)-19*C(m,5)-20*C(m,4)
            -21*C(m,3)-22*C(m,2))

def no_singleton_upper_bound(m):
    if m<75:
        raise ValueError("AH.7.86 improvement is established only for m>=75")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<75:
        raise ValueError("AH.7.86 universal bound is established only for m>=75")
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
            for counts in weak_compositions_bounded(total,25):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_26":minimum,"target_D26":target})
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
      "theorem":"For m>=75, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D26.",
      "twenty_six_set_counting":"A minimal generating subfamily for a 26-set has at most twenty-five members. If it has twenty-five, all twenty-five generators are pairs sharing the unique remaining point, hence form a star. Thus N26 <= g26 + sum_{r=2}^{24} C(a,r) + C(q,25), a=sum(g2,...,g25), q=g2.",
      "deficit":"D26>=C(m,26)-C(m,24)-2C(m,23)-3C(m,22)-4C(m,21)-5C(m,20)-6C(m,19)-7C(m,18)-8C(m,17)-9C(m,16)-10C(m,15)-11C(m,14)-12C(m,13)-13C(m,12)-14C(m,11)-15C(m,10)-16C(m,9)-17C(m,8)-18C(m,7)-19C(m,6)-20C(m,5)-21C(m,4)-22C(m,3)-23C(m,2).",
      "improvement":"D26-D25=C(m,26)-sum_{r=2}^{25}C(m,r). At m=74 the ratio sum/C(m,26)=24771889954322773/24462343575658548>1; at m=75 it is 667288635850128541/683323117738421175<1. Each ratio C(m,r)/C(m,26), r<26, decreases with m. Thus m=75 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D26,3*2^(m-2)) for m>=75.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(75,80)]}))
if __name__=="__main__":
    main()
