#!/usr/bin/env python3
"""AH.7.89: twenty-ninth-level obstruction for union semilattices."""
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

def generated_29sets_upper_bound(*counts):
    """counts g2,...,g29; the 28-generator extremal case is a star."""
    if len(counts)!=28 or min(counts)<0:
        raise ValueError("require twenty-eight nonnegative counts for sizes 2..29")
    q=counts[0]
    a=sum(counts[:-1])
    g29=counts[-1]
    return g29+binomial_prefix(a,27)+C(q,28)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 29."""
    if len(counts)!=28 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require twenty-eight nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,30):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<84:
        raise ValueError("AH.7.89 improvement is established only for m>=84")
    return (1<<m)-deficit(29,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<84:
        raise ValueError("AH.7.89 universal bound is established only for m>=84")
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
            for counts in weak_compositions_bounded(total,28):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(29,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_29":minimum,"target_D29":target})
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
      "theorem":"For m>=84, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D29.",
      "twenty_nine_set_counting":"A minimal generating subfamily for a 29-set has at most twenty-eight members. If it has twenty-eight, all twenty-eight generators are pairs sharing the unique remaining point, hence form a star. Thus N29 <= g29 + sum_{r=2}^{27} C(a,r) + C(q,28), a=sum(g2,...,g28), q=g2.",
      "deficit":"D29>=C(m,29)-C(m,27)-2C(m,26)-3C(m,25)-4C(m,24)-5C(m,23)-6C(m,22)-7C(m,21)-8C(m,20)-9C(m,19)-10C(m,18)-11C(m,17)-12C(m,16)-13C(m,15)-14C(m,14)-15C(m,13)-16C(m,12)-17C(m,11)-18C(m,10)-19C(m,9)-20C(m,8)-21C(m,7)-22C(m,6)-23C(m,5)-24C(m,4)-25C(m,3)-26C(m,2).",
      "improvement":"D29-D28=C(m,29)-sum_{r=2}^{28}C(m,r). At m=83 the ratio sum/C(m,29)=1434940909171763893/1420122812501139780>1; at m=84 it is 347858725549149087929/355702033909376392896<1. Each ratio C(m,r)/C(m,29), r<29, decreases with m. Thus m=84 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D29,3*2^(m-2)) for m>=84.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(84,89)]}))
if __name__=="__main__":
    main()
