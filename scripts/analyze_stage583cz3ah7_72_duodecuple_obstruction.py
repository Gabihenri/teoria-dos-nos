#!/usr/bin/env python3
"""AH.7.72: twelfth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse
import json
from math import comb
from pathlib import Path

def C(n: int, k: int) -> int:
    return comb(n, k) if n >= k else 0

def generated_12sets_upper_bound(q,t,u,v,w,x,y,z,r,s,h):
    """Upper bound for generated 12-sets; the 11-generator case is a star."""
    counts=(q,t,u,v,w,x,y,z,r,s,h)
    if min(counts)<0:
        raise ValueError("generator counts must be nonnegative")
    a=sum(counts[:-1])
    return h + sum(C(a,j) for j in range(2,11)) + C(q,11)

def missing_levels_lower_bound(m, *counts):
    """Accumulated lower bound on missing subsets of sizes 1 through 12."""
    if len(counts)!=11 or m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require eleven nonnegative counts with sum<=m and m>=1")
    q=counts[0]
    result=m+C(m,2)-q
    for k in range(3,13):
        gk=counts[k-2]
        a=sum(counts[:k-2])
        result += C(m,k)-gk-sum(C(a,j) for j in range(2,k-1))-C(q,k-1)
    return result

def no_singleton_deficit(m):
    return (C(m,12)-C(m,10)-2*C(m,9)-3*C(m,8)-4*C(m,7)
            -5*C(m,6)-6*C(m,5)-7*C(m,4)-8*C(m,3)-9*C(m,2))

def previous_deficit(m):
    return (C(m,11)-C(m,9)-2*C(m,8)-3*C(m,7)-4*C(m,6)
            -5*C(m,5)-6*C(m,4)-7*C(m,3)-8*C(m,2))

def no_singleton_upper_bound(m):
    if m<33:
        raise ValueError("the AH.7.72 improvement is established only for m>=33")
    return (1<<m)-no_singleton_deficit(m)

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<33:
        raise ValueError("the AH.7.72 universal bound is established only for m>=33")
    return max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def weak_compositions_bounded(total,slots,prefix=()):
    if slots==1:
        yield prefix+(total,)
        return
    for first in range(total+1):
        yield from weak_compositions_bounded(total-first,slots-1,prefix+(first,))

def audit_parameters(max_m=13):
    rows=[]
    for m in range(12,max_m+1):
        minimum=None
        vectors=0
        for total in range(m+1):
            for counts in weak_compositions_bounded(total,11):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({
            "m":m,
            "parameter_vectors":vectors,
            "minimum_missing_1_to_12":minimum,
            "target_D12":target
        })
    return rows

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--max-m",type=int,default=13)
    args=parser.parse_args()
    if not 12<=args.max_m<=14:
        raise SystemExit("--max-m must be in 12..14")
    rows=audit_parameters(args.max_m)
    result={
        "theorem":"For m>=33, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,12)+C(m,10)+2*C(m,9)+3*C(m,8)+4*C(m,7)+5*C(m,6)+6*C(m,5)+7*C(m,4)+8*C(m,3)+9*C(m,2).",
        "twelve_set_counting":"A minimal generating subfamily for a 12-set has at most eleven members. If it has eleven, all eleven generators are pairs sharing the unique remaining point, hence form a star. Thus N12 <= h + sum_{j=2}^{10} C(a,j) + C(q,11), a=q+t+u+v+w+x+y+z+r+s.",
        "deficit":"D12>=C(m,12)-C(m,10)-2C(m,9)-3C(m,8)-4C(m,7)-5C(m,6)-6C(m,5)-7C(m,4)-8C(m,3)-9C(m,2).",
        "improvement":"D12-D11=C(m,12)-sum_{j=2}^{11} C(m,j). At m=32 the ratio sum/C(m,12)=381643/364182>1; at m=33 it is 14342203/14784055<1. Each ratio C(m,j)/C(m,12), j<12, decreases with m. Thus m=33 is the first improvement.",
        "universal_bound":"mu <= max(2^m-D12,3*2^(m-2)) for m>=33.",
        "audit":rows,
        "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({
        "audited_m":len(rows),
        "parameter_vectors":sum(row["parameter_vectors"] for row in rows),
        "universal_bounds":[(m,universal_upper_bound(m)) for m in range(33,38)]
    }))
if __name__=="__main__":
    main()
