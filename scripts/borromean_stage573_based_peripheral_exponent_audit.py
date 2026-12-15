#!/usr/bin/env python3
"""Stage 573: exponent-sum audit of all based peripheral words under signed C3 actions.

This is an abelianization-level consistency test of the actual based words in
Stages 448-450. It does not test equality in the non-abelian presented group.
"""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CERT=ROOT/"certificados"
OUT=CERT/"borromean_stage573_based_peripheral_exponent_audit.json"

def load(name):
    return json.loads((CERT/name).read_text())

def exponent_vector(word):
    v=[0,0,0]
    for generator,exponent in word:
        i=int(generator[1:])-1
        v[i]+=int(exponent)
    return v

def mat_vec(matrix,vector):
    return [sum(matrix[i][j]*vector[j] for j in range(3)) for i in range(3)]

def unit(i,sign=1):
    return [sign if j==i else 0 for j in range(3)]

def main():
    h1=load("borromean_stage412_signed_cyclic_action_h1.json")
    c448=load("borromean_stage448_simultaneous_peripheral_normalization.json")
    c449=load("borromean_stage449_simultaneous_peripheral_normalization_boundary3.json")
    c450=load("borromean_stage450_simultaneous_peripheral_normalization_boundary2.json")
    c451=load("borromean_stage451_peripheral_synthesis_audit.json")
    c572=load("borromean_stage572_peripheral_homology_extension.json")
    assert h1["stage"]==412 and c451["stage"]==451 and c572["stage"]==572

    # Stage 451 fixes the common marking: boundary 1 -> m2,
    # boundary 2 -> m1, boundary 3 -> m3.
    components=[
      {"boundary":1,"doc":c448,"meridian_word":c448["based_meridian_lift"],
       "longitude_word":c448["based_longitude"],"matched_component":2},
      {"boundary":2,"doc":c450,"meridian_word":c450["based_meridian"],
       "longitude_word":c450["based_longitude"],"matched_component":1},
      {"boundary":3,"doc":c449,"meridian_word":c449["based_meridian_lift"],
       "longitude_word":c449["based_longitude"],"matched_component":3},
    ]
    base=[]
    for c in components:
        mu=exponent_vector(c["meridian_word"])
        lam=exponent_vector(c["longitude_word"])
        assert mu==unit(c["matched_component"]-1)
        assert lam==[0,0,0]
        base.append({
          "boundary_component":c["boundary"],
          "matched_wirtinger_component":c["matched_component"],
          "based_meridian_exponent_vector":mu,
          "based_longitude_exponent_vector":lam,
          "meridian_matches_named_component":True,
          "longitude_is_zero_in_ambient_H1":True
        })

    candidates=[]
    for key,mark in sorted(h1["candidate_markings"].items()):
        F=mark["transported_candidate_gamma_on_H1"]
        assert F==c572["results"][int(key)-1]["meridian_action_column_matrix"]
        rows=[]
        for c in components:
            mu=exponent_vector(c["meridian_word"])
            lam=exponent_vector(c["longitude_word"])
            image_mu=mat_vec(F,mu)
            image_lam=mat_vec(F,lam)
            target=next(i for i,x in enumerate(image_mu) if x)
            sign=image_mu[target]
            assert image_mu==unit(target,sign)
            assert image_lam==[0,0,0]
            rows.append({
              "boundary_component":c["boundary"],
              "source_wirtinger_component":c["matched_component"],
              "image_wirtinger_component":target+1,
              "meridian_orientation_sign":sign,
              "transported_meridian_exponent_vector":image_mu,
              "transported_longitude_exponent_vector":image_lam,
              "meridian_line_is_signed_unit":True,
              "longitude_remains_zero_in_ambient_H1":True
            })
        candidates.append({"candidate_marking":key,"matrix":F,"peripheral_word_tests":rows})

    payload={
      "stage":573,
      "status":"verified_based_peripheral_exponent_sums_under_three_signed_cyclic_actions",
      "inputs":[
        "certificados/borromean_stage412_signed_cyclic_action_h1.json",
        "certificados/borromean_stage448_simultaneous_peripheral_normalization.json",
        "certificados/borromean_stage449_simultaneous_peripheral_normalization_boundary3.json",
        "certificados/borromean_stage450_simultaneous_peripheral_normalization_boundary2.json",
        "certificados/borromean_stage451_peripheral_synthesis_audit.json",
        "certificados/borromean_stage572_peripheral_homology_extension.json"
      ],
      "convention":"Exponent-sum column vectors in the ordered Wirtinger meridians (m1,m2,m3); F columns are images of basis vectors.",
      "based_word_audit":base,
      "summary":{
        "based_peripheral_pairs_checked":3,
        "candidate_markings_checked":len(candidates),
        "candidate_pair_actions_checked":sum(len(x["peripheral_word_tests"]) for x in candidates),
        "all_based_meridians_have_expected_unit_exponent_sum":True,
        "all_based_longitudes_have_zero_ambient_H1_class":True,
        "all_signed_actions_transport_meridian_lines_to_signed_unit_vectors":True,
        "all_signed_actions_preserve_zero_longitude_exponent_sums":True,
        "nonabelian_peripheral_transport_established":False
      },
      "candidate_actions":candidates,
      "interpretation":[
        "The actual based meridian words from all three peripheral normalization certificates abelianize to the named Wirtinger meridian classes m2, m1, and m3 under the common marking.",
        "All three based longitude words have zero exponent-sum vector, consistent with the pairwise linking numbers of the Borromean components being zero.",
        "Each of the three signed cyclic corrections sends each meridian class to a signed meridian basis vector and keeps every longitude exponent-sum vector zero.",
        "This independently checks the based-word data against the H1 matrices and the Stage 451 boundary-to-meridian matching.",
        "The test cannot detect longitude orientation in ambient H1 because every preferred longitude is null-homologous; it also does not establish equality, conjugacy, or automorphism in the non-abelian group."
      ],
      "limitations":[
        "Only exponent sums are tested; no non-abelian word equality or normal-closure membership is decided.",
        "The based longitudes being zero in H1 does not make them trivial in the group.",
        "No based peripheral transport or automorphism of the full Borromean group is constructed."
      ],
      "next":"Stage 574 should move beyond abelianization by testing simultaneous based peripheral transport with explicit normal-closure witnesses, while preserving the distinction between bounded search failure and a proved obstruction."
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))

if __name__=="__main__":
    main()
