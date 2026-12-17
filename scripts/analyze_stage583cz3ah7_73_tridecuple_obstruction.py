#!/usr/bin/env python3
"""AH.7.73: thirteenth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse
import json
from math import comb
from pathlib import Path

def C(n,k):
    return comb(n,k) if n>=k else 0

def generated_13sets_upper_bound(q,t,u,v,w,x,y,z,r,s,h,i):
    """Upper bound for generated 13-sets; the 12-generator case is a star."""
    counts=(q,t,u,v,w,x,y,z,r,s,h,i)
    if min(counts)<0:
        raise ValueError("generator counts must be nonnegative")
    a=sum(counts[:-1])
    return i+sum(C(a,j) for j in range(2,12))+C(q,12)

def missing_levels_lower_bound(m,*counts):
    """Accumulated lower bound on missing subsets of sizes 1 through 13."""
    if len(counts)!=12 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require twelve nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    for k in range(3,14):
        gk=counts[k-2]
        a=sum(counts[:k-2])
        result += C(m,k)-gk-sum(C(a,j) for j in range(2,k-1))-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,13)-C(m,11)-2*C(m,10)-3*C(m,9)-4*C(m,8)
            -5*C(m,7)-6*C(m,6)-7*C(m,5)-8*C(m,4)
            -9*C(m,3)-10*C(m,2))

def previous_deficit(m):
    return (C(m,12)-C(m,10)-2*C(m,9)-3*C(m,8)-4*C(m,7)
            -5*C(m,6)-6*C(m,5)-7*C(m,4)-8*C(m,3)-9*C(m,2))

def no_singleton_upper_bound(m):
    if m<36:
        raise ValueError("the AH.7.73 improvement is established only for m>=36")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<36:
        raise ValueError("the AH.7.73 universal bound is established only for m>=36")
    return max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def weak_compositions_bounded(total,slots,prefix=()):
    if slots==1:
        yield prefix+(total,)
        return
    for first in range(total+1):
        yield from weak_compositions_bounded(total-first,slots-1,prefix+(first,))

def audit_parameters(max_m=13):
    rows=[]
    for m in range(13,max_m+1):
        minimum=None
        vectors=0
        for total in range(m+1):
            for counts in weak_compositions_bounded(total,12):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({"m":m,"parameter_vectors":vectors,
                     "minimum_missing_1_to_13":minimum,"target_D13":target})
    return rows

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--max-m",type=int,default=13)
    args=parser.parse_args()
    if not 13<=args.max_m<=14:
        raise SystemExit("--max-m must be in 13..14")
    rows=audit_parameters(args.max_m)
    result={
      "theorem":"For m>=36, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,13)+C(m,11)+2C(m,10)+3C(m,9)+4C(m,8)+5C(m,7)+6C(m,6)+7C(m,5)+8C(m,4)+9C(m,3)+10C(m,2).",
      "thirteen_set_counting":"A minimal generating subfamily for a 13-set has at most twelve members. If it has twelve, all twelve generators are pairs sharing the unique remaining point, hence form a star. Thus N13 <= i + sum_{j=2}^{11} C(a,j) + C(q,12), a=q+t+u+v+w+x+y+z+r+s+h.",
      "deficit":"D13>=C(m,13)-C(m,11)-2C(m,10)-3C(m,9)-4C(m,8)-5C(m,7)-6C(m,6)-7C(m,5)-8C(m,4)-9C(m,3)-10C(m,2).",
      "improvement":"D13-D12=C(m,13)-sum_{j=2}^{12}C(m,j). At m=35 the ratio sum/C(m,13)=22619591/21710850>1; at m=36 it is 2241812611/2310789600<1. Each ratio C(m,j)/C(m,13), j<13, decreases with m. Thus m=36 is the first improvement.",
      "universal_bound":"mu <= max(2^m-D13,3*2^(m-2)) for m>=36.",
      "audit":rows,
      "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),"parameter_vectors":sum(x["parameter_vectors"] for x in rows),
      "universal_bounds":[(m,universal_upper_bound(m)) for m in range(36,41)]}))
if __name__=="__main__":
    main()
