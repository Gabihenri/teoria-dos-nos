#!/usr/bin/env python3
"""AH.7.71: eleventh-level obstruction for union semilattices."""
from __future__ import annotations
import argparse
import json
from math import comb
from pathlib import Path

def C(n,k):
    return comb(n,k) if n>=k else 0

def generated_11sets_upper_bound(q,t,u,v,w,x,y,z,r):
    """Count 11-sets via minimal generating subfamilies; last case is a star."""
    counts=(q,t,u,v,w,x,y,z,r)
    if min(counts)<0:
        raise ValueError("generator counts must be nonnegative")
    s=sum(counts)
    return sum(C(s,j) for j in range(2,10))+C(q,10)

def missing_levels_lower_bound(m,q,t,u,v,w,x,y,z,r,s):
    """Lower bound on absent subsets of sizes 1..11 for a parameter vector."""
    counts=(q,t,u,v,w,x,y,z,r,s)
    if m<1 or min(counts)<0 or sum(counts)>m:
        raise ValueError("require m>=1 and total generator count<=m")
    a2=q+t
    a3=a2+u
    a4=a3+v
    a5=a4+w
    a6=a5+x
    a7=a6+y
    a8=a7+z
    a9=a8+r
    return (
        m+C(m,2)-q
        +C(m,3)-t-C(q,2)
        +C(m,4)-u-C(a2,2)-C(q,3)
        +C(m,5)-v-sum(C(a3,j) for j in (2,3))-C(q,4)
        +C(m,6)-w-sum(C(a4,j) for j in (2,3,4))-C(q,5)
        +C(m,7)-x-sum(C(a5,j) for j in (2,3,4,5))-C(q,6)
        +C(m,8)-y-sum(C(a6,j) for j in (2,3,4,5,6))-C(q,7)
        +C(m,9)-z-sum(C(a7,j) for j in (2,3,4,5,6,7))-C(q,8)
        +C(m,10)-r-sum(C(a8,j) for j in (2,3,4,5,6,7,8))-C(q,9)
        +C(m,11)-s-sum(C(a9,j) for j in (2,3,4,5,6,7,8,9))-C(q,10)
    )

def no_singleton_deficit(m):
    return (C(m,11)-C(m,9)-2*C(m,8)-3*C(m,7)-4*C(m,6)
            -5*C(m,5)-6*C(m,4)-7*C(m,3)-8*C(m,2))

def previous_deficit(m):
    return (C(m,10)-C(m,8)-2*C(m,7)-3*C(m,6)-4*C(m,5)
            -5*C(m,4)-6*C(m,3)-7*C(m,2))

def no_singleton_upper_bound(m):
    if m>=30:
        return (1<<m)-no_singleton_deficit(m)
    if m>=27:
        return (1<<m)-previous_deficit(m)
    if m>=24:
        return (1<<m)-C(m,9)+C(m,7)+2*C(m,6)+3*C(m,5)+4*C(m,4)+5*C(m,3)+6*C(m,2)
    if m>=21:
        return (1<<m)-C(m,8)+C(m,6)+2*C(m,5)+3*C(m,4)+4*C(m,3)+5*C(m,2)
    if m>=18:
        return (1<<m)-C(m,7)+C(m,5)+2*C(m,4)+3*C(m,3)+4*C(m,2)
    if m>=15:
        return (1<<m)-C(m,6)+C(m,4)+2*C(m,3)+3*C(m,2)
    if m>=12:
        return (1<<m)-C(m,5)+C(m,3)+2*C(m,2)
    if m>=9:
        return (1<<m)-C(m,4)+C(m,2)
    if m>=6:
        return (1<<m)-C(m,3)
    if m>=2:
        return (1<<m)-C(m,2)
    return 2

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    return 2 if m<2 else max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def weak_compositions_bounded(total,slots,prefix=()):
    if slots==1:
        yield prefix+(total,)
        return
    for first in range(total+1):
        yield from weak_compositions_bounded(total-first,slots-1,prefix+(first,))

def audit_parameters(max_m=14):
    rows=[]
    for m in range(11,max_m+1):
        minimum=None
        vectors=0
        for total in range(m+1):
            for counts in weak_compositions_bounded(total,10):
                value=missing_levels_lower_bound(m,*counts)
                minimum=value if minimum is None else min(minimum,value)
                vectors+=1
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({
            "m":m,
            "parameter_vectors":vectors,
            "minimum_missing_1_to_11":minimum,
            "target_D11":target,
            "previous_D10":previous_deficit(m),
            "no_singleton_mu_upper":no_singleton_upper_bound(m),
            "singleton_mu_upper":singleton_upper_bound(m),
            "universal_mu_upper":universal_upper_bound(m)
        })
    return rows

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--max-m",type=int,default=14)
    a=p.parse_args()
    if not 11<=a.max_m<=15:
        raise SystemExit("--max-m must be in 11..15")
    rows=audit_parameters(a.max_m)
    result={
        "theorem":"For m>=30, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,11)+C(m,9)+2*C(m,8)+3*C(m,7)+4*C(m,6)+5*C(m,5)+6*C(m,4)+7*C(m,3)+8*C(m,2).",
        "eleven_set_counting":"A minimal generating subfamily for an 11-set has at most ten members. If it has ten, all ten generators are pairs sharing the unique remaining point, hence form a star. Thus N11 <= s + sum_{j=2}^9 C(a,j) + C(q,10), a=q+t+u+v+w+x+y+z+r.",
        "deficit":"D11>=C(m,11)-C(m,9)-2C(m,8)-3C(m,7)-4C(m,6)-5C(m,5)-6C(m,4)-7C(m,3)-8C(m,2).",
        "improvement":"D11-D10=C(m,11)-sum_{j=2}^{10} C(m,j). At m=29 the ratio sum/C(m,11)=629647/596505>1; at m=30 it is 1827899/1883700<1. Each ratio C(m,j)/C(m,11), j<11, decreases with m. Hence the first improvement is m=30.",
        "universal_bound":"mu <= max(2^m-D11,3*2^(m-2)) for m>=30.",
        "audit":rows,
        "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),"parameter_vectors":sum(r["parameter_vectors"] for r in rows),"universal_bounds":[(r["m"],r["universal_mu_upper"]) for r in rows]}))
if __name__=="__main__":
    main()
