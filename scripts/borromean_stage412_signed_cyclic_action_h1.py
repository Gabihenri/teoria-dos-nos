#!/usr/bin/env python3
"""Stage 412: signed H1 action and orientation correction for the order-three symmetry."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
STAGE373=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
STAGE397=ROOT/"certificados/borromean_stage397_marked_action_peripheral_comparison.json"
STAGE411=ROOT/"certificados/borromean_stage411_axis_longitude_peripheral_marking.json"
OUT=ROOT/"certificados/borromean_stage412_signed_cyclic_action_h1.json"

def matmul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

def transpose(a):
    return [list(x) for x in zip(*a)]

def matvec(a,v):
    return [sum(a[i][j]*v[j] for j in range(3)) for i in range(3)]

def signed_letter(word):
    assert len(word)==1 and abs(word[0]) in (1,2,3)
    return word[0]

def permutation_matrix(images):
    # images[j] is the signed image of basis vector e_(j+1)
    m=[[0]*3 for _ in range(3)]
    for j,a in enumerate(images):
        m[abs(a)-1][j]=1 if a>0 else -1
    return m

def main():
    s373=json.loads(STAGE373.read_text())
    s397=json.loads(STAGE397.read_text())
    s411=json.loads(STAGE411.read_text())
    assert s373["stage"]==373 and s397["stage"]==397 and s411["stage"]==411

    gamma=s373["automorphisms"]["gamma"]
    gamma_images=[signed_letter([1 if g=="x1" else 2 if g=="x2" else 3 for g,e in gamma[f"x{i}"] if e==1]) for i in (1,2,3)]
    # Verify the Artin images have the cyclic permutation on H1, even
    # though two of the free words are conjugated/nontrivial.
    gamma_H1=[[0]*3 for _ in range(3)]
    for j in (1,2,3):
        for g,e in gamma[f"x{j}"]:
            gamma_H1[{"x1":0,"x2":1,"x3":2}[g]][j-1]+=e
    assert gamma_H1==[[0,0,1],[1,0,0],[0,1,0]]

    sigma_images=[]
    comp=s397["meridian_conjugacy_class_comparison"]
    for name in ("x1","x2","x3"):
        label=comp[name]["sigma_image_under_identity_marking"]
        sigma_images.append(int(label[1:]))
    sigma_H1=permutation_matrix(sigma_images)
    assert sigma_H1==[[0,0,1],[1,0,0],[0,1,0]]

    results={}
    for label,data in s411["cyclic_component_markings"].items():
        images=data["candidate_strand_meridian_images"]
        F=permutation_matrix([signed_letter(images[str(i)]) for i in (1,2,3)])
        # F is orthogonal, so F^-1=F^T. Transport gamma to the target H1 basis.
        alpha=matmul(matmul(F,gamma_H1),transpose(F))
        v=data["abelianization"]
        neg=[i for i,x in enumerate(v) if x==-1]
        assert len(neg)==1 and all(x in (-1,1) for x in v)
        D=[[(-1 if i==neg[0] else 1) if i==j else 0 for j in range(3)] for i in range(3)]
        corrected_action=matmul(matmul(D,alpha),D)
        corrected_longitude=matvec(D,v)
        results[label]={
            "generator_map_matrix_F":F,
            "transported_candidate_gamma_on_H1":alpha,
            "candidate_longitude_vector":v,
            "single_component_orientation_matrix_D":D,
            "corrected_candidate_gamma_on_H1":corrected_action,
            "corrected_candidate_longitude_vector":corrected_longitude,
            "checks":{
                "F_is_signed_permutation":all(sum(abs(x) for x in row)==1 for row in F),
                "D_is_single_component_sign_reversal":sum(1 for i in range(3) if D[i][i]==-1)==1,
                "corrected_action_equals_geometric_sigma_on_H1":corrected_action==sigma_H1,
                "corrected_longitude_equals_positive_linking_vector":corrected_longitude==[1,1,1]
            }
        }
        assert all(results[label]["checks"].values())

    payload={
      "stage":412,
      "status":"homological_orientation_correction_found_lift_to_group_unverified",
      "inputs":[
        "certificados/borromean_stage373_braid_axis_peripheral_group.json",
        "certificados/borromean_stage397_marked_action_peripheral_comparison.json",
        "certificados/borromean_stage411_axis_longitude_peripheral_marking.json"
      ],
      "conventions":{
        "basis":"ordered Wirtinger meridians (m1,m2,m3)",
        "geometric_sigma":"m1->m2, m2->m3, m3->m1 on H1",
        "candidate_gamma":"x1->x2, x2->x3, x3->x1 on H1",
        "matrix_convention":"columns are images of basis vectors"
      },
      "geometric_sigma_H1":sigma_H1,
      "candidate_markings":results,
      "conclusion":"For each of the three certified cyclic component markings, the transported candidate order-three action differs from the geometric cyclic action by signs on exactly one target meridian. Reversing that one meridian orientation conjugates the signed action matrix to the geometric 3-cycle and simultaneously changes the candidate longitude homology vector to (1,1,1). Thus the Stage 411 homological discrepancy is removable at the level of signed H1 data by one component orientation reversal.",
      "limitations":[
        "The diagonal sign correction is currently a change of peripheral orientation coordinates on H1, not yet a certified automorphism of the Borromean group or a homeomorphism of its exterior.",
        "No based-word conjugacy between the full candidate and geometric actions has been proved.",
        "No lift of the sign correction to the full peripheral torus systems (meridian and longitude together) is certified here.",
        "No isomorphism of the unfilled four-component exterior groups preserving all peripheral subgroups is established.",
        "No equivariant ambient isotopy of the four-component links is established."
      ],
      "next_question":"Does the required single-component sign reversal lift to one of the certified automorphisms of the Borromean group/face-pairing complex, with the induced longitude sign and based peripheral paths?"
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(json.dumps(payload,indent=2))

if __name__=="__main__":
    main()
