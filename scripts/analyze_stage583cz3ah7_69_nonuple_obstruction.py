#!/usr/bin/env python3
"""AH.7.69: ninth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse
import json
from math import comb
from pathlib import Path

def C(n,k):
    return comb(n,k) if n>=k else 0

def generated_9sets_upper_bound(q,t,u,v,w,x,y):
    """Upper bound from minimal generating subfamilies of sizes 2..8."""
    if min(q,t,u,v,w,x,y)<0:
        raise ValueError("generator counts must be nonnegative")
    s=q+t+u+v+w+x+y
    return sum(C(s,j) for j in range(2,8))+C(q,8)

def missing_levels_lower_bound(m,q,t,u,v,w,x,y,z):
    if m<1 or min(q,t,u,v,w,x,y,z)<0 or q+t+u+v+w+x+y+z>m:
        raise ValueError("require m>=1 and q+t+u+v+w+x+y+z<=m")
    s3=q+t+u
    s4=q+t+u+v
    s5=q+t+u+v+w
    s6=q+t+u+v+w+x
    s7=q+t+u+v+w+x+y
    return (
        m + C(m,2)-q
        + C(m,3)-t-C(q,2)
        + C(m,4)-u-sum(C(s2,j) for s2 in [q+t] for j in [2])-C(q,3)
        + C(m,5)-v-sum(C(s3,j) for j in [2,3])-C(q,4)
        + C(m,6)-w-sum(C(s4,j) for j in [2,3,4])-C(q,5)
        + C(m,7)-x-sum(C(s5,j) for j in [2,3,4,5])-C(q,6)
        + C(m,8)-y-sum(C(s6,j) for j in [2,3,4,5,6])-C(q,7)
        + C(m,9)-z-sum(C(s7,j) for j in [2,3,4,5,6,7])-C(q,8)
    )

def no_singleton_deficit(m):
    return C(m,9)-C(m,7)-2*C(m,6)-3*C(m,5)-4*C(m,4)-5*C(m,3)-6*C(m,2)

def previous_deficit(m):
    return C(m,8)-C(m,6)-2*C(m,5)-3*C(m,4)-4*C(m,3)-5*C(m,2)

def no_singleton_upper_bound(m):
    if m>=24:
        return (1<<m)-no_singleton_deficit(m)
    if m>=21:
        return (1<<m)-previous_deficit(m)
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

def audit_parameters(max_m=16):
    rows=[]
    for m in range(9,max_m+1):
        minimum=min(
            missing_levels_lower_bound(m,q,t,u,v,w,x,y,z)
            for q in range(m+1)
            for t in range(m-q+1)
            for u in range(m-q-t+1)
            for v in range(m-q-t-u+1)
            for w in range(m-q-t-u-v+1)
            for x in range(m-q-t-u-v-w+1)
            for y in range(m-q-t-u-v-w-x+1)
            for z in range(m-q-t-u-v-w-x-y+1)
        )
        target=no_singleton_deficit(m)
        assert minimum>=target,(m,minimum,target)
        rows.append({
            "m":m,
            "minimum_missing_1_to_9":minimum,
            "target_D9":target,
            "previous_D8":previous_deficit(m),
            "no_singleton_mu_upper":no_singleton_upper_bound(m),
            "singleton_mu_upper":singleton_upper_bound(m),
            "universal_mu_upper":universal_upper_bound(m)
        })
    return rows

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--max-m",type=int,default=16)
    a=p.parse_args()
    if not 9<=a.max_m<=18:
        raise SystemExit("--max-m must be in 9..18")
    rows=audit_parameters(a.max_m)
    result={
        "theorem":"For m>=24, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,9)+C(m,7)+2*C(m,6)+3*C(m,5)+4*C(m,4)+5*C(m,3)+6*C(m,2).",
        "nine_set_counting":"A minimal generating subfamily for a 9-set has at most eight members. If it has eight, all eight generators are pairs sharing the unique remaining point, hence form a star. Thus N9 <= z + sum_{j=2}^7 C(s,j) + C(q,8), s=q+t+u+v+w+x+y.",
        "deficit":"D9>=C(m,9)-C(m,7)-2C(m,6)-3C(m,5)-4C(m,4)-5C(m,3)-6C(m,2).",
        "improvement":"D9-D8=C(m,9)-sum_{j=2}^8 C(m,j). At m=23 this equals -63756; at m=24 the ratio sum/C(m,9)=55287/56848<1. Each ratio C(m,j)/C(m,9), j<9, decreases with m, so the first improvement is m=24.",
        "universal_bound":"mu <= max(2^m-D9,3*2^(m-2)) for m>=24.",
        "audit":rows,
        "scope":"structural combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),"universal_bounds":[(r["m"],r["universal_mu_upper"]) for r in rows]}))
if __name__=="__main__":
    main()
