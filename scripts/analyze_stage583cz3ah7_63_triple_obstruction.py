#!/usr/bin/env python3
"""AH.7.63: triple-level obstruction for union semilattices."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from math import comb

def triple_generation_upper_bound(m,q,t):
    """At most t + C(q,2) distinct triples can be generated."""
    if min(m,q,t)<0 or q+t>m: raise ValueError("require q,t >= 0 and q+t <= m")
    return t+comb(q,2)

def missing_levels_lower_bound(m,q,t):
    """Lower bound on missing sets of sizes 1, 2 and 3."""
    if m<1 or min(q,t)<0 or q+t>m: raise ValueError("invalid parameters")
    missing_singletons=m
    missing_pairs=comb(m,2)-q
    missing_triples=comb(m,3)-triple_generation_upper_bound(m,q,t)
    return missing_singletons+missing_pairs+missing_triples

def no_singleton_upper_bound(m):
    if m<2: return 2
    if m>=6: return (1<<m)-comb(m,3)
    return (1<<m)-comb(m,2)

def singleton_upper_bound(m):
    if m<2:return 2
    return 3*(1<<(m-2))

def universal_upper_bound(m):
    if m<2:return 2
    return max(no_singleton_upper_bound(m),singleton_upper_bound(m))

def audit_arithmetic(max_m=30):
    rows=[]
    for m in range(4,max_m+1):
        minimum=min(missing_levels_lower_bound(m,q,t)
                    for q in range(m+1) for t in range(m-q+1))
        assert minimum>=comb(m,3)
        rows.append({"m":m,"minimum_missing_levels_bound":minimum,
                     "target_binomial_m_3":comb(m,3),
                     "no_singleton_mu_upper":no_singleton_upper_bound(m),
                     "singleton_mu_upper":singleton_upper_bound(m),
                     "universal_mu_upper":universal_upper_bound(m)})
    return rows

def main():
    p=argparse.ArgumentParser();p.add_argument("--output",type=Path,required=True)
    p.add_argument("--max-m",type=int,default=30);a=p.parse_args()
    if not 4<=a.max_m<=100:raise SystemExit("--max-m must be in 4..100")
    rows=audit_arithmetic(a.max_m)
    result={"theorem":"For m>=6, a connected incidence family of m non-singleton generators on m points generates at most 2^m-C(m,3) distinct unions.",
      "proof_certificate":"For q distinct 2-generators and t distinct 3-generators, q+t<=m; at most t+C(q,2) triples are generated. Missing singletons, pairs and triples total at least C(m,3).",
      "arithmetic_audit":rows,
      "universal_bound":"mu <= max(2^m-C(m,3), 3*2^(m-2)) for m>=6",
      "scope":"symbolic counting argument plus exhaustive integer-parameter audit; no claim of sharpness for m>=5"}
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"checked_m":len(rows),"universal_bounds":[(r["m"],r["universal_mu_upper"]) for r in rows]}))
if __name__=="__main__":main()
