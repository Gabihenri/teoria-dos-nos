#!/usr/bin/env python3
"""AH.7.76: sixteenth-level obstruction for union semilattices."""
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

def generated_16sets_upper_bound(*counts):
    """counts g2,...,g16; the 15-generator case is a star."""
    if len(counts)!=15 or min(counts)<0:
        raise ValueError("require fifteen nonnegative counts for sizes 2..16")
    q=counts[0]
    a=sum(counts[:-1])
    g16=counts[-1]
    return g16+binomial_prefix(a,14)+C(q,15)

def missing_levels_lower_bound(m,*counts):
    """Lower bound on missing subsets in levels 1 through 16."""
    if len(counts)!=15 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require fifteen nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    a=0
    for k in range(3,17):
        a += counts[k-3]
        gk=counts[k-2]
        result += C(m,k)-gk-binomial_prefix(a,k-2)-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,16)-C(m,14)-2*C(m,13)-3*C(m,12)-4*C(m,11)
            -5*C(m,10)-6*C(m,9)-7*C(m,8)-8*C(m,7)
            -9*C(m,6)-10*C(m,5)-11*C(m,4)-12*C(m,3)-13*C(m,2))

def previous_deficit(m):
    return (C(m,15)-C(m,13)-2*C(m,12)-3*C(m,11)-4*C(m,10)
            -5*C(m,9)-6*C(m,8)-7*C(m,7)-8*C(m,6)
            -9*C(m,5)-10*C(m,4)-11*C(m,3)-12*C(m,2))

def no_singleton_upper_bound(m):
    if m<45:
        raise ValueError("AH.7.76 improvement is established only for m>=45")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<45:
        raise ValueError("AH.7.76 universal bound is established only for m>=45")
    return max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def weak_compositions_bounded(total,slots,prefix=()):
    if slots==1:
        yield prefix+(total,)
        return
    for first in range(total+1):
        yield from weak_compositions_bounded(total-first,slots-1,prefix+(first,))

def audit_parameters(min_m=10,max_m=11):
    rows=[]
    for m in range(min_m,max_m+1):
        minimum=None
        vectors=0
        for total in range(m+1):
            for counts in weak_compositions_bounded(total,15):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_16":minimum,"target_D16":target})
    return rows

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--min-m",type=int,default=10)
    parser.add_argument("--max-m",type=int,default=11)
    args=parser.parse_args()
    if not 10<=args.min_m<=args.max_m<=11:
        raise SystemExit("--min-m and --max-m must satisfy 10<=min<=max<=11")
    rows=audit_parameters(args.min_m,args.max_m)
    result={
      "theorem":"For m>=45, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,16)+C(m,14)+2C(m,13)+3C(m,12)+4C(m,11)+5C(m,10)+6C(m,9)+7C(m,8)+8C(m,7)+9C(m,6)+10C(m,5)+11C(m,4)+12C(m,3)+13C(m,2).",
      "sixteen_set_counting":"A minimal generating subfamily for a 16-set has at most fifteen members. If it has fifteen, all fifteen generators are pairs sharing the unique remaining point, hence form a star. Thus N16 <= g16 + sum_{r=2}^{14} C(a,r) + C(q,15), a=sum(g2,...,g15).",
      "deficit":"D16>=C(m,16)-C(m,14)-2C(m,13)-3C(m,12)-4C(m,11)-5C(m,10)-6C(m,9)-7C(m,8)-8C(m,7)-9C(m,6)-10C(m,5)-11C(m,4)-12C(m,3)-13C(m,2).",
      "improvement":"D16-D15=C(m,16)-sum_{r=2}^{15}C(m,r). At m=44 the ratio is 525039179/510054842>1; at m=45 it is 314001200737/323313211485<1. Each ratio C(m,r)/C(m,16), r<16, decreases with m. Thus m=45 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D16,3*2^(m-2)) for m>=45.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),
      "parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(45,50)]}))
if __name__=="__main__":
    main()
