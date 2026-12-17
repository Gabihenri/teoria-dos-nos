#!/usr/bin/env python3
"""AH.7.66: sixth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse
import json
from math import comb
from pathlib import Path

def C(n, k):
    return comb(n, k) if n >= k else 0

def generated_6sets_upper_bound(q, t, u, v):
    """Count minimal generating subfamilies of sizes 2..5."""
    if min(q, t, u, v) < 0:
        raise ValueError("q,t,u,v must be nonnegative")
    s = q + t + u + v
    # A minimal cover of a 6-set has at most five members. If it
    # has five, all members are 2-sets and form a 5-edge star.
    return C(s, 2) + C(s, 3) + C(s, 4) + C(q, 5)

def missing_levels_lower_bound(m, q, t, u, v, w):
    if m < 1 or min(q, t, u, v, w) < 0 or q+t+u+v+w > m:
        raise ValueError("require m>=1 and q+t+u+v+w<=m")
    s3 = q+t+u
    s4 = q+t+u+v
    return (
        m + C(m, 2)-q
        + C(m, 3)-t-C(q, 2)
        + C(m, 4)-u-C(q+t, 2)-C(q, 3)
        + C(m, 5)-v-C(s3, 2)-C(s3, 3)-C(q, 4)
        + C(m, 6)-w-generated_6sets_upper_bound(q, t, u, v)
    )

def no_singleton_deficit(m):
    return C(m, 6)-C(m, 4)-2*C(m, 3)-3*C(m, 2)

def no_singleton_upper_bound(m):
    if m >= 15:
        return (1 << m)-no_singleton_deficit(m)
    if m >= 12:
        return (1 << m)-C(m, 5)+C(m, 3)+2*C(m, 2)
    if m >= 9:
        return (1 << m)-C(m, 4)+C(m, 2)
    if m >= 6:
        return (1 << m)-C(m, 3)
    if m >= 2:
        return (1 << m)-C(m, 2)
    return 2

def singleton_upper_bound(m):
    return 2 if m < 2 else 3*(1 << (m-2))

def universal_upper_bound(m):
    if m < 2:
        return 2
    return max(no_singleton_upper_bound(m), singleton_upper_bound(m))

def audit_parameters(max_m=30):
    rows = []
    for m in range(6, max_m+1):
        minimum = min(
            missing_levels_lower_bound(m, q, t, u, v, w)
            for q in range(m+1)
            for t in range(m-q+1)
            for u in range(m-q-t+1)
            for v in range(m-q-t-u+1)
            for w in range(m-q-t-u-v+1)
        )
        target = no_singleton_deficit(m)
        assert minimum >= target
        rows.append({
            "m": m,
            "minimum_missing_1_to_6": minimum,
            "target_C6_minus_C4_minus_2C3_minus_3C2": target,
            "previous_C5_minus_C3_minus_2C2": C(m, 5)-C(m, 3)-2*C(m, 2),
            "no_singleton_mu_upper": no_singleton_upper_bound(m),
            "singleton_mu_upper": singleton_upper_bound(m),
            "universal_mu_upper": universal_upper_bound(m)
        })
    return rows

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-m", type=int, default=30)
    args = parser.parse_args()
    if not 15 <= args.max_m <= 100:
        raise SystemExit("--max-m must be in 15..100")
    rows = audit_parameters(args.max_m)
    result = {
        "theorem": "For m>=15, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,6)+C(m,4)+2*C(m,3)+3*C(m,2).",
        "six_set_counting": "A minimal generating subfamily for a 6-set has 2..5 members. If it has five, each member has one private point and must also contain the unique remaining point; hence all five are 2-sets forming a star.",
        "proof_inequality": "With q,t,u,v,w the numbers of generators of sizes 2..6 and q+t+u+v+w<=m, the bounds at levels 3..6 use respectively t+C(q,2); u+C(q+t,2)+C(q,3); v+C(q+t+u,2)+C(q+t+u,3)+C(q,4); w+C(q+t+u+v,2)+C(q+t+u+v,3)+C(q+t+u+v,4)+C(q,5). Summing missing levels 1..6 gives D>=C(m,6)-C(m,4)-2*C(m,3)-3*C(m,2).",
        "improvement_threshold": "For m>=15, C(m,6)-C(m,4)-2C(m,3)-3C(m,2) >= C(m,5)-C(m,3)-2C(m,2).",
        "universal_bound": "mu <= max(2^m-C(m,6)+C(m,4)+2*C(m,3)+3*C(m,2), 3*2^(m-2)) for m>=15",
        "audit": rows,
        "scope": "combinatorial upper bound and exhaustive integer-parameter audit; no sharpness claim"
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({
        "audited_m": len(rows),
        "universal_bounds": [(r["m"], r["universal_mu_upper"]) for r in rows]
    }))
if __name__ == "__main__":
    main()
