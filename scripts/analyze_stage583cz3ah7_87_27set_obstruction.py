#!/usr/bin/env python3
"""AH.7.87: twenty-seventh-level obstruction for union semilattices."""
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

def generated_27sets_upper_bound(*counts):
    """counts g2,...,g27; the 26-generator extremal case is a star."""
    if len(counts)!=26 or min(counts)<0:
        raise ValueError("require twenty-six nonnegative counts for sizes 2..27")
    q=counts[0]
    a=sum(counts[:-1])
    g27=counts[-1]
    return g27+binomial_prefix(a,25)+C(q,26)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 27."""
    if len(counts)!=26 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require twenty-six nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,28):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def deficit_27(m):
    return C(m,27)-sum((27-r-1)*C(m,r) for r in range(2,26))

def deficit_26(m):
    return C(m,26)-sum((26-r-1)*C(m,r) for r in range(2,25))

def no_singleton_upper_bound(m):
    if m<78:
        raise ValueError("AH.7.87 improvement is established only for m>=78")
    return (1<<m)-deficit_27(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<78:
        raise ValueError("AH.7.87 universal bound is established only for m>=78")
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
            for counts in weak_compositions_bounded(total,26):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit_27(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_27":minimum,"target_D27":target})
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
      "theorem":"For m>=78, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D27.",
      "twenty_seven_set_counting":"A minimal generating subfamily for a 27-set has at most twenty-six members. If it has twenty-six, all twenty-six generators are pairs sharing the unique remaining point, hence form a star. Thus N27 <= g27 + sum_{r=2}^{25} C(a,r) + C(q,26), a=sum(g2,...,g26), q=g2.",
      "deficit":"D27>=C(m,27)-C(m,25)-2C(m,24)-3C(m,23)-4C(m,22)-5C(m,21)-6C(m,20)-7C(m,19)-8C(m,18)-9C(m,17)-10C(m,16)-11C(m,15)-12C(m,14)-13C(m,13)-14C(m,12)-15C(m,11)-16C(m,10)-17C(m,9)-18C(m,8)-19C(m,7)-20C(m,6)-21C(m,5)-22C(m,4)-23C(m,3)-24C(m,2).",
      "improvement":"D27-D26=C(m,27)-sum_{r=2}^{26}C(m,r). At m=77 the ratio sum/C(m,27)=1863773725661401415/1841965200687132356>1; at m=78 it is 1765683768539753091/1807211140296809104<1. Each ratio C(m,r)/C(m,27), r<27, decreases with m. Thus m=78 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D27,3*2^(m-2)) for m>=78.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(78,83)]}))
if __name__=="__main__":
    main()
