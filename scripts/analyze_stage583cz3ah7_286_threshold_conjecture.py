#!/usr/bin/env python3
"""AH.7.286: audit the conjectural threshold m_k = 3k-3."""
from __future__ import annotations
import argparse, hashlib, json
from math import comb
from pathlib import Path

def C(m: int, r: int) -> int:
    return comb(m,r) if m >= r >= 0 else 0

def delta(k: int, m: int) -> int:
    return C(m,k)-C(m,k-1)-sum(C(m,r) for r in range(2,k-1))

def normalized_identity_residual(k: int, m: int) -> int:
    # k*Delta = (m-2k+1) C(m,k-1) - k*sum_{r=2}^{k-2} C(m,r)
    return k*delta(k,m)-((m-2*k+1)*C(m,k-1)-k*sum(C(m,r) for r in range(2,k-1)))

def audit(k_min: int=3, k_max: int=500) -> dict:
    rows=[]
    for k in range(k_min,k_max+1):
        m0,m1=3*k-4,3*k-3
        left,right=delta(k,m0),delta(k,m1)
        assert left <= 0, (k,m0,left)
        assert right > 0, (k,m1,right)
        assert normalized_identity_residual(k,m0)==0
        assert normalized_identity_residual(k,m1)==0
        rows.append({
            "k":k,"candidate_threshold":m1,
            "delta_at_3k_minus_4_sign":(left>0)-(left<0),
            "delta_at_3k_minus_3_sign":(right>0)-(right<0),
            "left_digits":len(str(abs(left))),"right_digits":len(str(abs(right))),
            "left_sha256":hashlib.sha256(str(left).encode()).hexdigest(),
            "right_sha256":hashlib.sha256(str(right).encode()).hexdigest()
        })
    return {"k_min":k_min,"k_max":k_max,"tested_cases":len(rows),
      "candidate":"m_k=3k-3",
      "verified_finite_range":"For every integer k in [3,500], Delta_k(3k-4)<=0 and Delta_k(3k-3)>0, by exact integer arithmetic.",
      "normalization":"Delta_k(m)/C(m,k-1)=(m-2k+1)/k-sum_{r=2}^{k-2} C(m,r)/C(m,k-1)",
      "monotonicity":"For fixed k>=3, the linear term strictly increases with m; each lower-binomial ratio strictly decreases for m>=k. Thus the normalized difference is strictly increasing on the integer domain m>=k.",
      "threshold_inference":"Within each tested k, monotonicity plus the two endpoint signs certifies the first positive integer m is 3k-3. For k=3 the value at 3k-4 is zero.",
      "status":"finite computational confirmation; the all-k endpoint inequalities remain conjectural, not proved.",
      "rows":rows}

def main() -> None:
    p=argparse.ArgumentParser(); p.add_argument("--output",type=Path,required=True); p.add_argument("--k-max",type=int,default=500); a=p.parse_args()
    result=audit(3,a.k_max)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:result[k] for k in ("k_min","k_max","tested_cases","candidate","status")}))
if __name__=="__main__": main()
