#!/usr/bin/env python3
"""AH.7.99: thirty-ninth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse
import json
from functools import lru_cache
from math import comb
from pathlib import Path

def C(n,k):
    return comb(n,k) if n>=k>=0 else 0

@lru_cache(maxsize=None)
def binomial_prefix(n,kmax):
    return sum(C(n,r) for r in range(2,kmax+1))

def generated_39sets_upper_bound(*counts):
    """counts g2,...,g39; the 38-generator extremal case is a star."""
    if len(counts)!=38 or min(counts)<0:
        raise ValueError("require thirty-eight nonnegative counts for sizes 2..39")
    q=counts[0]
    a=sum(counts[:-1])
    g39=counts[-1]
    return g39+binomial_prefix(a,37)+C(q,38)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 39."""
    if len(counts)!=38 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require thirty-eight nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,40):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def deficit(k,m):
    return C(m,k)-sum((k-r-1)*C(m,r) for r in range(2,k-1))

def no_singleton_upper_bound(m):
    if m<114:
        raise ValueError("AH.7.99 improvement is established only for m>=114")
    return (1<<m)-deficit(39,m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<114:
        raise ValueError("AH.7.99 universal bound is established only for m>=114")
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
            for counts in weak_compositions_bounded(total,38):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=deficit(39,m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_39":minimum,"target_D39":target})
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
      "theorem":"For m>=114, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-D39.",
      "thirty_nine_set_counting":"A minimal generating subfamily for a 39-set has at most thirty-eight members. If it has thirty-eight, all generators are pairs sharing the unique remaining point, hence form a star. Thus N39 <= g39 + sum_{r=2}^{37} C(a,r) + C(q,38), a=sum(g2,...,g38), q=g2.",
      "deficit":"D39>=C(m,39)-C(m,37)-2C(m,36)-3C(m,35)-4C(m,34)-5C(m,33)-6C(m,32)-7C(m,31)-8C(m,30)-9C(m,29)-10C(m,28)-11C(m,27)-12C(m,26)-13C(m,25)-14C(m,24)-15C(m,23)-16C(m,22)-17C(m,21)-18C(m,20)-19C(m,19)-20C(m,18)-21C(m,17)-22C(m,16)-23C(m,15)-24C(m,14)-25C(m,13)-26C(m,12)-27C(m,11)-28C(m,10)-29C(m,9)-30C(m,8)-31C(m,7)-32C(m,6)-33C(m,5)-34C(m,4)-35C(m,3)-36C(m,2).",
      "improvement":"D39-D38=C(m,39)-sum_{r=2}^{38} C(m,r). At m=113 the ratio sum/C(m,39)=7360749228780589336811338493/7315821786068788766720527350>1; at m=114 it is 43669084515221634059712011057/44480196459298235701660806288<1. Each ratio C(m,r)/C(m,39), r<39, decreases with m. Thus m=114 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D39,3*2^(m-2)) for m>=114.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(114,119)]}))
if __name__=="__main__":
    main()
