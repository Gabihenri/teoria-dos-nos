#!/usr/bin/env python3
"""AH.7.67: seventh-level obstruction for union semilattices."""
from __future__ import annotations
import argparse
import json
from math import comb
from pathlib import Path

def C(n, k):
    return comb(n, k) if n >= k else 0

def generated_7sets_upper_bound(q, t, u, v, w):
    """Upper bound from minimal generating subfamilies of sizes 2..6."""
    if min(q, t, u, v, w) < 0:
        raise ValueError("generator counts must be nonnegative")
    s = q+t+u+v+w
    return C(s, 2)+C(s, 3)+C(s, 4)+C(s, 5)+C(q, 6)

def missing_levels_lower_bound(m, q, t, u, v, w, x):
    if m < 1 or min(q,t,u,v,w,x) < 0 or q+t+u+v+w+x > m:
        raise ValueError("require m>=1 and q+t+u+v+w+x<=m")
    s3=q+t+u
    s4=q+t+u+v
    s5=q+t+u+v+w
    return (
        m + C(m,2)-q
        + C(m,3)-t-C(q,2)
        + C(m,4)-u-C(q+t,2)-C(q,3)
        + C(m,5)-v-C(s3,2)-C(s3,3)-C(q,4)
        + C(m,6)-w-C(s4,2)-C(s4,3)-C(s4,4)-C(q,5)
        + C(m,7)-x-generated_7sets_upper_bound(q,t,u,v,w)
    )

def no_singleton_deficit(m):
    return C(m,7)-C(m,5)-2*C(m,4)-3*C(m,3)-4*C(m,2)

def previous_deficit(m):
    return C(m,6)-C(m,4)-2*C(m,3)-3*C(m,2)

def no_singleton_upper_bound(m):
    if m >= 18:
        return (1 << m)-no_singleton_deficit(m)
    if m >= 15:
        return (1 << m)-previous_deficit(m)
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
    for m in range(7,max_m+1):
        minimum=min(
            missing_levels_lower_bound(m,q,t,u,v,w,x)
            for q in range(m+1)
            for t in range(m-q+1)
            for u in range(m-q-t+1)
            for v in range(m-q-t-u+1)
            for w in range(m-q-t-u-v+1)
            for x in range(m-q-t-u-v-w+1)
        )
        target=no_singleton_deficit(m)
        assert minimum >= target, (m,minimum,target)
        rows.append({
            "m":m,
            "minimum_missing_1_to_7":minimum,
            "target_C7_minus_C5_minus_2C4_minus_3C3_minus_4C2":target,
            "previous_C6_minus_C4_minus_2C3_minus_3C2":previous_deficit(m),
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
    if not 18 <= a.max_m <= 35:
        raise SystemExit("--max-m must be in 18..35")
    rows=audit_parameters(a.max_m)
    result={
        "theorem":"For m>=18, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,7)+C(m,5)+2*C(m,4)+3*C(m,3)+4*C(m,2).",
        "seven_set_counting":"A minimal generating subfamily of a 7-set has at most six members. If it has six, all six generators are pairs sharing the unique non-private point, hence form a star. Therefore N7 <= x+C(s,2)+C(s,3)+C(s,4)+C(s,5)+C(q,6), s=q+t+u+v+w.",
        "deficit":"Summing missing subsets at levels 1..7 yields D>=C(m,7)-C(m,5)-2C(m,4)-3C(m,3)-4C(m,2).",
        "improvement":"The new deficit is at least the AH.7.66 deficit for every m>=18.",
        "universal_bound":"mu <= max(2^m-C(m,7)+C(m,5)+2C(m,4)+3C(m,3)+4C(m,2), 3*2^(m-2)) for m>=18.",
        "audit":rows,
        "scope":"combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),"universal_bounds":[(r["m"],r["universal_mu_upper"]) for r in rows]}))
if __name__=="__main__":
    main()
