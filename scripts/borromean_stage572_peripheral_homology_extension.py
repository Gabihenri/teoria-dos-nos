#!/usr/bin/env python3
"""Stage 572: peripheral-homology compatibility audit for the three H1 corrections.

This is a necessary-condition audit only. It does not construct a group
automorphism or a homeomorphism of the link exterior.
"""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
H1=ROOT/"certificados/borromean_stage412_signed_cyclic_action_h1.json"
ST571=ROOT/"certificados/borromean_van_kampen_conjugated_lift_stage571.json"
PER=ROOT/"certificados/borromean_stage451_peripheral_synthesis_audit.json"
OUT=ROOT/"certificados/borromean_stage572_peripheral_homology_extension.json"

def transpose(a):
    return [list(row) for row in zip(*a)]

def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]

def mt(a):
    return transpose(a)

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

def neg(a):
    return [[-x for x in row] for row in a]

def block_diag(a,b):
    n,m=len(a),len(b)
    out=[[0]*(m+n) for _ in range(n+m)]
    for i in range(n):
        for j in range(n): out[i][j]=a[i][j]
    for i in range(m):
        for j in range(m): out[n+i][n+j]=b[i][j]
    return out

def determinant3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
           -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
           +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))

def main():
    h1=json.loads(H1.read_text())
    st571=json.loads(ST571.read_text())
    per=json.loads(PER.read_text())
    assert h1["stage"]==412 and st571["stage"]==571
    assert per["stage"]==451
    expected=[[1,-1,-1],[-1,1,-1],[-1,-1,1]]
    found=[]
    J=[[0]*6 for _ in range(6)]
    for i in range(3):
        J[i][i+3]=1
        J[i+3][i]=-1

    for key,mark in h1["candidate_markings"].items():
        D=mark["single_component_orientation_matrix_D"]
        gamma=mark["transported_candidate_gamma_on_H1"]
        F=mt(gamma)  # Stage 412 stores images as rows; convert to column convention.
        signs=[F[1][0],F[2][1],F[0][2]]
        assert signs in expected
        assert all(F[i][j]==0 for i in range(3) for j in range(3)
                   if (i,j) not in ((1,0),(2,1),(0,2)))
        assert sorted([abs(x) for row in F for x in row])==[0]*6+[1]*3
        # The same component-orientation sign must act on meridian and longitude
        # to preserve the oriented intersection pairing on each boundary torus.
        A=block_diag(F,F)
        lhs=mm(mm(mt(A),J),A)
        assert lhs==J
        assert determinant3(F) in (-1,1)
        assert determinant3(A)==1
        assert D==[[1 if i==j and D[i][j]>0 else (-1 if i==j else 0)
                    for j in range(3)] for i in range(3)]
        # Compare the induced meridian action with Stage 571's row-image record.
        st=next(x for x in st571["summary"]["h1_actions_for_three_corrections"]
                if x["signs"]==signs)
        assert st["images_on_H1"]==gamma
        found.append({
            "candidate_marking":key,
            "signs":signs,
            "meridian_action_column_matrix":F,
            "peripheral_action_on_ordered_basis_mu1_mu2_mu3_lambda1_lambda2_lambda3":A,
            "preserves_boundary_intersection_form":True,
            "determinant_meridian_action":determinant3(F),
            "determinant_six_dimensional_peripheral_action":1,
            "same_sign_on_meridian_and_longitude_required":True,
            "stage571_h1_action_matches":True
        })

    assert len(found)==3
    payload={
      "stage":572,
      "status":"all_three_homological_peripheral_extensions_compatible",
      "inputs":[
        "certificados/borromean_stage412_signed_cyclic_action_h1.json",
        "certificados/borromean_van_kampen_conjugated_lift_stage571.json",
        "certificados/borromean_stage451_peripheral_synthesis_audit.json"
      ],
      "conventions":{
        "boundary_basis":"(mu_1,mu_2,mu_3,lambda_1,lambda_2,lambda_3)",
        "intersection_matrix":"J=[[0,I],[-I,0]]",
        "matrix_convention":"columns are images of basis vectors",
        "peripheral_orientation":"outward-normal-first; <mu_i,lambda_i>=+1"
      },
      "necessary_condition":{
        "rule":"A component orientation sign on the meridian must be accompanied by the same sign on its longitude for the induced map of oriented boundary tori to preserve the intersection pairing.",
        "extension":"If F is the signed cyclic action on meridian classes, the corresponding six-dimensional peripheral action is diag(F,F).",
        "test":"A^T J A = J"
      },
      "results":found,
      "summary":{
        "candidate_markings_checked":len(found),
        "peripheral_extensions_preserving_intersection_form":sum(x["preserves_boundary_intersection_form"] for x in found),
        "six_dimensional_determinants_all_plus_one":all(x["determinant_six_dimensional_peripheral_action"]==1 for x in found),
        "stage571_meridian_actions_reproduced":all(x["stage571_h1_action_matches"] for x in found),
        "peripheral_homology_obstruction_found":False
      },
      "interpretation":[
        "All three Stage 412 signed cyclic corrections admit a formally compatible extension to the direct sum of the three peripheral H1 groups.",
        "The extension is forced at the level of oriented torus intersection forms: reversing a meridian orientation also reverses the corresponding longitude orientation.",
        "Thus the present obstruction is not detected by peripheral homology or intersection pairing.",
        "This is only a homological action on the direct sum of boundary H1 groups. It is not a based-word map, an automorphism of the Borromean group, or a homeomorphism of the exterior.",
        "Stage 571's bounded non-abelian search remains negative and limited to its explicitly stated search class."
      ],
      "limitations":[
        "No images of based longitude words under a group automorphism are established.",
        "No simultaneous based peripheral map on pi_1 is constructed.",
        "No automorphism of the full peripheral system or ambient homeomorphism is claimed.",
        "The six-dimensional direct-sum action is a necessary-condition model, not a realization theorem."
      ],
      "next":"Stage 573 should test whether any signed cyclic candidate can extend from the peripheral homology action to explicit based words, using the Stage 448-450 simultaneous conjugators and exact relator certificates; distinguish failure of a bounded search from a proof of obstruction."
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))

if __name__=="__main__":
    main()
