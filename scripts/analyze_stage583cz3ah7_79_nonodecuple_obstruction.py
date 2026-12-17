#!/usr/bin/env python3
"""AH.7.79: nineteenth-level obstruction for union semilattices."""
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

def generated_19sets_upper_bound(*counts):
    """counts g2,...,g19; the 18-generator case is a star."""
    if len(counts)!=18 or min(counts)<0:
        raise ValueError("require eighteen nonnegative counts for sizes 2..19")
    q=counts[0]
    a=sum(counts[:-1])
    g19=counts[-1]
    return g19+binomial_prefix(a,17)+C(q,18)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 19."""
    if len(counts)!=18 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require eighteen nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,20):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,19)-C(m,17)-2*C(m,16)-3*C(m,15)-4*C(m,14)
            -5*C(m,13)-6*C(m,12)-7*C(m,11)-8*C(m,10)
            -9*C(m,9)-10*C(m,8)-11*C(m,7)-12*C(m,6)
            -13*C(m,5)-14*C(m,4)-15*C(m,3)-16*C(m,2))

def previous_deficit(m):
    return (C(m,18)-C(m,16)-2*C(m,15)-3*C(m,14)-4*C(m,13)
            -5*C(m,12)-6*C(m,11)-7*C(m,10)-8*C(m,9)
            -9*C(m,8)-10*C(m,7)-11*C(m,6)-12*C(m,5)
            -13*C(m,4)-14*C(m,3)-15*C(m,2))

def no_singleton_upper_bound(m):
    if m<54:
        raise ValueError("AH.7.79 improvement is established only for m>=54")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<54:
        raise ValueError("AH.7.79 universal bound is established only for m>=54")
    return max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def weak_compositions_bounded(total,slots,prefix=()):
    if slots==1:
        yield prefix+(total,)
        return
    for first in range(total+1):
        yield from weak_compositions_bounded(total-first,slots-1,prefix+(first,))

def audit_parameters(min_m=7,max_m=8):
    rows=[]
    for m in range(min_m,max_m+1):
        minimum=None
        vectors=0
        for total in range(m+1):
            for counts in weak_compositions_bounded(total,18):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_19":minimum,"target_D19":target})
    return rows

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--min-m",type=int,default=7)
    parser.add_argument("--max-m",type=int,default=8)
    args=parser.parse_args()
    if not 7<=args.min_m<=args.max_m<=8:
        raise SystemExit("--min-m and --max-m must satisfy 7<=min<=max<=8")
    rows=audit_parameters(args.min_m,args.max_m)
    result={
      "theorem":"For m>=54, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,19)+C(m,17)+2C(m,16)+3C(m,15)+4C(m,14)+5C(m,13)+6C(m,12)+7C(m,11)+8C(m,10)+9C(m,9)+10C(m,8)+11C(m,7)+12C(m,6)+13C(m,5)+14C(m,4)+15C(m,3)+16C(m,2).",
      "nineteen_set_counting":"A minimal generating subfamily for a 19-set has at most eighteen members. If it has eighteen, all eighteen generators are pairs sharing the unique remaining point, hence form a star. Thus N19 <= g19 + sum_{r=2}^{17} C(a,r) + C(q,18), a=sum(g2,...,g18).",
      "deficit":"D19>=C(m,19)-C(m,17)-2C(m,16)-3C(m,15)-4C(m,14)-5C(m,13)-6C(m,12)-7C(m,11)-8C(m,10)-9C(m,9)-10C(m,8)-11C(m,7)-12C(m,6)-13C(m,5)-14C(m,4)-15C(m,3)-16C(m,2).",
      "improvement":"D19-D18=C(m,19)-sum_{r=2}^{18}C(m,r). At m=53 the ratio sum/C(m,19)=1147496691709/1122946772675>1; at m=54 it is 30367454177/31217053140<1. Each ratio C(m,r)/C(m,19), r<19, decreases with m. Thus m=54 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D19,3*2^(m-2)) for m>=54.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(54,59)]}))
if __name__=="__main__":
    main()
