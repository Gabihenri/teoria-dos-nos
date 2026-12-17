#!/usr/bin/env python3
"""AH.7.77: seventeenth-level obstruction for union semilattices."""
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

def generated_17sets_upper_bound(*counts):
    """counts g2,...,g17; the 16-generator case is a star."""
    if len(counts)!=16 or min(counts)<0:
        raise ValueError("require sixteen nonnegative counts for sizes 2..17")
    q=counts[0]
    a=sum(counts[:-1])
    g17=counts[-1]
    return g17+binomial_prefix(a,15)+C(q,16)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 17."""
    if len(counts)!=16 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require sixteen nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,18):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,17)-C(m,15)-2*C(m,14)-3*C(m,13)-4*C(m,12)
            -5*C(m,11)-6*C(m,10)-7*C(m,9)-8*C(m,8)
            -9*C(m,7)-10*C(m,6)-11*C(m,5)-12*C(m,4)
            -13*C(m,3)-14*C(m,2))

def previous_deficit(m):
    return (C(m,16)-C(m,14)-2*C(m,13)-3*C(m,12)-4*C(m,11)
            -5*C(m,10)-6*C(m,9)-7*C(m,8)-8*C(m,7)
            -9*C(m,6)-10*C(m,5)-11*C(m,4)-12*C(m,3)-13*C(m,2))

def no_singleton_upper_bound(m):
    if m<48:
        raise ValueError("AH.7.77 improvement is established only for m>=48")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<48:
        raise ValueError("AH.7.77 universal bound is established only for m>=48")
    return max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def weak_compositions_bounded(total,slots,prefix=()):
    if slots==1:
        yield prefix+(total,)
        return
    for first in range(total+1):
        yield from weak_compositions_bounded(total-first,slots-1,prefix+(first,))

def audit_parameters(min_m=9,max_m=10):
    rows=[]
    for m in range(min_m,max_m+1):
        minimum=None
        vectors=0
        for total in range(m+1):
            for counts in weak_compositions_bounded(total,16):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_17":minimum,"target_D17":target})
    return rows

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--min-m",type=int,default=9)
    parser.add_argument("--max-m",type=int,default=10)
    args=parser.parse_args()
    if not 9<=args.min_m<=args.max_m<=10:
        raise SystemExit("--min-m and --max-m must satisfy 9<=min<=max<=10")
    rows=audit_parameters(args.min_m,args.max_m)
    result={
      "theorem":"For m>=48, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,17)+C(m,15)+2C(m,14)+3C(m,13)+4C(m,12)+5C(m,11)+6C(m,10)+7C(m,9)+8C(m,8)+9C(m,7)+10C(m,6)+11C(m,5)+12C(m,4)+13C(m,3)+14C(m,2).",
      "seventeen_set_counting":"A minimal generating subfamily for a 17-set has at most sixteen members. If it has sixteen, all sixteen generators are pairs sharing the unique remaining point, hence form a star. Thus N17 <= g17 + sum_{r=2}^{15} C(a,r) + C(q,16), a=sum(g2,...,g16).",
      "deficit":"D17>=C(m,17)-C(m,15)-2C(m,14)-3C(m,13)-4C(m,12)-5C(m,11)-6C(m,10)-7C(m,9)-8C(m,8)-9C(m,7)-10C(m,6)-11C(m,5)-12C(m,4)-13C(m,3)-14C(m,2).",
      "improvement":"D17-D16=C(m,17)-sum_{r=2}^{16}C(m,r). At m=47 this is -72579728004; at m=48 it is 120116886727. Each ratio C(m,r)/C(m,17), r<17, decreases with m. Thus m=48 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D17,3*2^(m-2)) for m>=48.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(48,53)]}))
if __name__=="__main__":
    main()
