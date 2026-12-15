#!/usr/bin/env python3
"""Stage 410: exact mutual normal-closure witnesses and marked group isomorphism."""
# Reproducible CI verification of both normal-closure inclusions.
import importlib.util,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"scripts/borromean_stage404_magnus_ideal_degree4.py"
BRAID=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
SEMI=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
REDUNDANCY=ROOT/"certificados/borromean_stage408_redundant_closure_relator.json"
STAGE409=ROOT/"certificados/borromean_stage409_two_relator_comparison.json"
OUT=ROOT/"certificados/borromean_stage410_exact_normal_closure_equality.json"
spec=importlib.util.spec_from_file_location("stage404",SOURCE)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def conjugate(u,w):
    return m.reduce_word(u+w+m.inverse_word(u))
def main():
    braid=json.loads(BRAID.read_text())
    semi_data=json.loads(SEMI.read_text())
    redundancy=json.loads(REDUNDANCY.read_text())
    stage409=json.loads(STAGE409.read_text())
    ids={"x1":1,"x2":2,"x3":3}
    raw=[m.parse_rows(braid["borromean_filling"]["closure_relators"][f"r{i}"],ids) for i in (1,2,3)]
    psi={1:(1,),2:(-2,1),3:(-3,)}
    flip={1:(1,),2:(2,),3:(-3,)}
    cand_all=[m.substitute(m.substitute(w,psi),flip) for w in raw]
    C1,C2=cand_all[:2]
    A,B=[m.parse_rows(w,{"g68":2,"g665":1,"g668":3})
         for w in semi_data["source_presentation"]["distinct_relators_after_tietze"]]
    c=(-1,2)       # g665^-1*g68
    u=(-2,1,3)     # g68^-1*g665*g668
    uc=m.reduce_word(u+c)
    # Verify all four exact free-group identities independently.
    eq_c2 = C2 == conjugate(c,m.inverse_word(B))
    eq_A = A == m.reduce_word(conjugate(u,C2)+C1)
    eq_C1 = C1 == m.reduce_word(conjugate(uc,B)+A)
    eq_B = B == conjugate(m.inverse_word(c),m.inverse_word(C2))
    # Both inclusions of normal closures:
    # C2 is a conjugate of B^-1; C1 is a conjugate of B times A.
    # B is a conjugate of C2^-1; A is a conjugate of C2 times C1.
    cand_in_semi = eq_c2 and eq_C1
    semi_in_cand = eq_B and eq_A
    payload={
      "stage":410,
      "basis":["g665","g68","g668"],
      "candidate_generators_after_tietze_and_marking":{
        "C1":list(C1),"C2":list(C2),"redundant_third_relator_removed":True
      },
      "semisimplicial_relators":{"A":list(A),"B":list(B)},
      "conjugators":{"c_g665_inverse_g68":list(c),"u_g68_inverse_g665_g668":list(u),
                     "u_times_c":list(uc)},
      "exact_free_group_identities":{
        "C2_equals_c_B_inverse_c_inverse":eq_c2,
        "A_equals_u_C2_u_inverse_times_C1":eq_A,
        "C1_equals_uc_B_uc_inverse_times_A":eq_C1,
        "B_equals_c_inverse_C2_inverse_c":eq_B
      },
      "normal_closure_inclusions":{
        "candidate_relators_in_semisimplicial_normal_closure":cand_in_semi,
        "semisimplicial_relators_in_candidate_normal_closure":semi_in_cand,
        "normal_closures_equal":cand_in_semi and semi_in_cand
      },
      "conclusion":"The two normal closures in the same free group F3 are equal. Therefore the Tietze-reduced semisimplicial presentation and the two-relator closed-braid candidate presentation define the same marked quotient group under the stated generator identification.",
      "proof_structure":{
        "candidate_to_semisimplicial":"C2 is conjugate to B^-1; C1=(u*c)B(u*c)^-1*A.",
        "semisimplicial_to_candidate":"B=c^-1*C2^-1*c; A=u*C2*u^-1*C1.",
        "redundancy":"Stage 408 proves the third closed-braid relator is redundant."
      },
      "limitations":[
        "This establishes equality of the presented groups under the explicit marking, not an ambient isotopy of the corresponding link pairs.",
        "The geometric identification of the candidate braid axis with the original geometric axis/peripheral system remains a separate topological problem.",
        "Peripheral conjugacy and orientation conventions must still be checked before asserting equivalence of marked peripheral pairs."
      ]
    }
    if not payload["normal_closure_inclusions"]["normal_closures_equal"]:
        raise SystemExit("Exact mutual normal-closure verification failed")
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\\n")
    print(json.dumps(payload,indent=2))
if __name__=="__main__": main()
