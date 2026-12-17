#!/usr/bin/env python3
"""AH.7.68: eighth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse
import json
from math import comb
from pathlib import Path

def C(n, k):
    return comb(n, k) if n >= k else 0

def generated_8sets_upper_bound(q, t, u, v, w, x):
    """Count candidates from minimal generating subfamilies of sizes 2..7."""
    if min(q, t, u, v, w, x) < 0:
        raise ValueError("generator counts must be nonnegative")
    s = q+t+u+v+w+x
    return sum(C(s, j) for j in range(2, 7)) + C(q, 7)

def missing_levels_lower_bound(m, q, t, u, v, w, x, y):
    if m < 1 or min(q,t,u,v,w,x,y) < 0 or q+t+u+v+w+x+y > m:
        raise ValueError("require m>=1 and q+t+u+v+w+x+y<=m")
    s3=q+t+u
    s4=q+t+u+v
    s5=q+t+u+v+w
    s6=q+t+u+v+w+x
    return (
        m + C(m,2)-q
        + C(m,3)-t-C(q,2)
        + C(m,4)-u-C(q+t,2)-C(q,3)
        + C(m,5)-v-C(s3,2)-C(s3,3)-C(q,4)
        + C(m,6)-w-C(s4,2)-C(s4,3)-C(s4,4)-C(q,5)
        + C(m,7)-x-C(s5,2)-C(s5,3)-C(s5,4)-C(s5,5)-C(q,6)
        + C(m,8)-y-generated_8sets_upper_bound(q,t,u,v,w,x)
    )

def no_singleton_deficit(m):
    return C(m,8)-C(m,6)-2*C(m,5)-3*C(m,4)-4*C(m,3)-5*C(m,2)

def previous_deficit(m):
    return C(m,7)-C(m,5)-2*C(m,4)-3*C(m,3)-4*C(m,2)

def no_singleton_upper_bound(m):
    if m >= 21:
        return (1 << m)-no_singleton_deficit(m)
    if m >= 18:
        return (1 << m)-previous_deficit(m)
    if m >= 15:
        return (1 << m)-C(m,6)+C(m,4)+2*C(m,3)+3*C(m,2)
    if m >= 12:
        return (1 << m)-C(m,5)+C(m,3)+2*C(m,2)
    if m >= 9:
        return (1 << m)-C(m,4)+C(m,2)
    if m >= 6:
        return (1 << m)-C(m,3)
    if m >= 2:
        return (1 << m)-C(m,2)
    return 2

def singleton_upper_bound(m):
    return 2 if m < 2 else 3*(1 << (m-2))

def universal_upper_bound(m):
    if m < 2:
        return 2
    return max(no_singleton_upper_bound(m), singleton_upper_bound(m))

def audit_parameters(max_m=25):
    rows=[]
    for m in range(8,max_m+1):
        minimum=min(
            missing_levels_lower_bound(m,q,t,u,v,w,x,y)
            for q in range(m+1)
            for t in range(m-q+1)
            for u in range(m-q-t+1)
            for v in range(m-q-t-u+1)
            for w in range(m-q-t-u-v+1)
            for x in range(m-q-t-u-v-w+1)
            for y in range(m-q-t-u-v-w-x+1)
        )
        target=no_singleton_deficit(m)
        assert minimum >= target, (m,minimum,target)
        rows.append({
            "m":m,
            "minimum_missing_1_to_8":minimum,
            "target_C8_minus_C6_minus_2C5_minus_3C4_minus_4C3_minus_5C2":target,
            "previous_C7_minus_C5_minus_2C4_minus_3C3_minus_4C2":previous_deficit(m),
            "no_singleton_mu_upper":no_singleton_upper_bound(m),
            "singleton_mu_upper":singleton_upper_bound(m),
            "universal_mu_upper":universal_upper_bound(m)
        })
    return rows

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--max-m",type=int,default=25)
    a=p.parse_args()
    if not 21 <= a.max_m <= 30:
        raise SystemExit("--max-m must be in 21..30")
    rows=audit_parameters(a.max_m)
    result={
        "theorem":"For m>=21, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,8)+C(m,6)+2*C(m,5)+3*C(m,4)+4*C(m,3)+5*C(m,2).",
        "eight_set_counting":"A minimal generating subfamily for an 8-set has at most seven members. If it has seven, all seven generators are pairs sharing the unique remaining point, hence form a star. Therefore N8 <= y + sum_{j=2}^6 C(s,j) + C(q,7), s=q+t+u+v+w+x.",
        "deficit":"Summing missing subsets at levels 1..8 gives D>=C(m,8)-C(m,6)-2C(m,5)-3C(m,4)-4C(m,3)-5C(m,2).",
        "improvement":"The new deficit is at least the AH.7.67 deficit for every m>=21. After division by C(m,8), each ratio C(m,j)/C(m,8), j<8, decreases with m; at m=21 their sum for j=2..7 is 99209/101745<1.",
        "universal_bound":"mu <= max(2^m-C(m,8)+C(m,6)+2C(m,5)+3C(m,4)+4C(m,3)+5C(m,2), 3*2^(m-2)) for m>=21.",
        "audit":rows,
        "scope":"combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),"universal_bounds":[(r["m"],r["universal_mu_upper"]) for r in rows]}))
if __name__=="__main__":
    main()
