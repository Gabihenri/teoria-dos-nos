#!/usr/bin/env python3
"""AH.7.64: fourth-level obstruction for union semilattices."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from math import comb

def C(n,k):
    return comb(n,k) if n>=k else 0

def generated_triples_upper_bound(q,t):
    if min(q,t)<0: raise ValueError("q,t must be nonnegative")
    return t+C(q,2)

def generated_quadruples_upper_bound(q,t,u):
    """Bound via one generator, two generators, or three pair-generators."""
    if min(q,t,u)<0: raise ValueError("q,t,u must be nonnegative")
    return u+C(q,2)+q*t+C(t,2)+C(q,3)

def missing_levels_lower_bound(m,q,t,u):
    if m<1 or min(q,t,u)<0 or q+t+u>m:
        raise ValueError("require m>=1 and q+t+u<=m")
    return (m + (C(m,2)-q)
            + (C(m,3)-generated_triples_upper_bound(q,t))
            + (C(m,4)-generated_quadruples_upper_bound(q,t,u)))

def no_singleton_upper_bound(m):
    if m>=9: return (1<<m)-C(m,4)+C(m,2)
    if m>=6: return (1<<m)-C(m,3)
    if m>=2: return (1<<m)-C(m,2)
    return 2

def singleton_upper_bound(m):
    return 2 if m<2 else 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<2:return 2
    return max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def audit_parameters(max_m=40):
    rows=[]
    for m in range(4,max_m+1):
        minimum=min(missing_levels_lower_bound(m,q,t,u)
                    for q in range(m+1)
                    for t in range(m-q+1)
                    for u in range(m-q-t+1))
        target=C(m,4)-C(m,2)
        assert minimum>=target
        if m>=9: assert target>=C(m,3)
        rows.append({"m":m,"minimum_missing_1_to_4":minimum,
                     "target_C4_minus_C2":target,
                     "previous_C3_bound":C(m,3),
                     "no_singleton_mu_upper":no_singleton_upper_bound(m),
                     "singleton_mu_upper":singleton_upper_bound(m),
                     "universal_mu_upper":universal_upper_bound(m)})
    return rows

def main():
    p=argparse.ArgumentParser();p.add_argument("--output",type=Path,required=True)
    p.add_argument("--max-m",type=int,default=40);a=p.parse_args()
    if not 9<=a.max_m<=100:raise SystemExit("--max-m must be in 9..100")
    rows=audit_parameters(a.max_m)
    result={"theorem":"For m>=9, a connected incidence family of m non-singleton generators on m points has mu <= 2^m-C(m,4)+C(m,2).",
      "quadruple_counting":"Every generated 4-set is a generator of size 4, a union of two generators of sizes 2/3, or a union of three 2-generators. The respective upper bounds are u, C(q,2)+q*t+C(t,2), and C(q,3).",
      "proof_inequality":"q+t+u<=m; C(q,2)<=C(m,2); C(q+t,2)<=C(m,2); C(q,3)<=C(m,3). Hence missing sets of sizes 1..4 >= C(m,4)-C(m,2), which is >= C(m,3) for m>=9.",
      "universal_bound":"mu <= max(2^m-C(m,4)+C(m,2), 3*2^(m-2)) for m>=9",
      "audit":rows,
      "scope":"combinatorial upper bound plus exhaustive integer-parameter audit; not a sharpness claim"}
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"audited_m":len(rows),"universal_bounds":[(r["m"],r["universal_mu_upper"]) for r in rows]}))
if __name__=="__main__":main()
