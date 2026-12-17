#!/usr/bin/env python3
"""AH.7.287: analytic proof certificate for the universal linear threshold."""
from __future__ import annotations
import argparse, json
from math import comb
from pathlib import Path

def C(m: int, r: int) -> int:
    return comb(m, r) if 0 <= r <= m else 0

def delta(k: int, m: int) -> int:
    return C(m,k)-C(m,k-1)-sum(C(m,r) for r in range(2,k-1))

def left_correction_bound(k: int) -> tuple[int,int]:
    # B_k = 3/[2(2k-1)] + 3/(4k) + 3/(2k+1)
    numerator = 3*(2*k-3)
    denominator = 4*k*(2*k-1)*(2*k+1)
    return numerator, denominator  # 3/k - B_k

def induction_gap_numerator(k: int) -> int:
    # 2 f(k)-f(k+1) = 4(2k+1)^2(2k^2-7k+9) /
    #                 [3(2k-3)(2k-1)].
    return 2*k*k-7*k+9

def right_gap_numerator(k: int) -> int:
    # (k-2)/k - 2k(k-1)/[(2k-1)(k+2)]
    return k*k-8*k+4

def finite_base_cases() -> list[dict[str,int]]:
    return [{"k":k,"delta_left":delta(k,3*k-4),"delta_right":delta(k,3*k-3)}
            for k in range(3,12)]

def audit() -> dict:
    bases=finite_base_cases()
    assert bases[0]["delta_left"]==0 and bases[0]["delta_right"]>0
    assert all(x["delta_left"]<0 and x["delta_right"]>0 for x in bases[1:])
    assert 2**9*3*21 > 4*12*23*25  # 2^9 > f(12)=4*12*23*25/(3*21)
    assert induction_gap_numerator(12)>0
    assert left_correction_bound(12)[0]>0
    assert right_gap_numerator(8)>0
    assert all(right_gap_numerator(k)>0 for k in range(8,10000))
    assert all(induction_gap_numerator(k)>0 for k in range(12,10000))
    return {
      "stage":"AH.7.287",
      "theorem":"For every integer k>=3, the first integer m>=k for which Delta_k(m)>0 is m=3k-3.",
      "definition":"Delta_k(m)=C(m,k)-C(m,k-1)-sum_{r=2}^{k-2}C(m,r)",
      "normalized_identity":"Delta_k(m)/C(m,k-1)=(m-2k+1)/k-sum_{r=2}^{k-2} C(m,r)/C(m,k-1)",
      "monotonicity":"For fixed k, the normalized expression is strictly increasing in m>=k because each lower-binomial ratio strictly decreases.",
      "left_endpoint_proof":"At m=3k-4, ratio terms T_j=2^-j product_{i=0}^{j-1}(1-c_i), c_i=3i/(2k-2+i). Bernoulli gives product>=1-sum c_i. Summing and extending the correction gives B_k=3/[2(2k-1)]+3/(4k)+3/(2k+1). For k>=12, 2^(-(k-3)) < 3/k-B_k, hence sum T_j>1-3/k and Delta<0. Cases k=3,...,11 are checked exactly.",
      "left_tail_induction":"Let f(k)=4k(2k-1)(2k+1)/(3(2k-3)). At k=12, 2^9>f(12). Also 2f(k)-f(k+1)=4(2k+1)^2(2k^2-7k+9)/(3(2k-3)(2k-1))>0; therefore 2^(k-3)>f(k) for all k>=12.",
      "right_endpoint_proof":"At m=3k-3, T_j=2^-j product_{i=0}^{j-1}(1-c_i), c_i=(3i+1)/(2k-1+i), which increases with i. Thus sum T_j < (1-c_0)/(1+c_1)=2k(k-1)/((2k-1)(k+2)) < (k-2)/k for k>=8 because k^2-8k+4>0. Cases k=3,...,7 are checked exactly.",
      "finite_base_cases":bases,
      "scope":"The endpoint inequalities and monotonicity prove the universal threshold theorem for all integers k>=3. This concerns the deficit sequence only; it does not prove extension of inherited graph-structural lemmas, sharpness, attainability, optimality, or novelty."
    }

def main() -> None:
    p=argparse.ArgumentParser(); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
    result=audit(); a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"stage":result["stage"],"theorem":result["theorem"],"base_cases":len(result["finite_base_cases"])}))
if __name__=="__main__": main()
