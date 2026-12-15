#!/usr/bin/env python3
"""Stage 424: exact abelianization and peripheral-word homology audit.

Reads the Wirtinger presentation from Stage 329 and cyclic peripheral
candidates from Stage 421. Computes exponent-sum vectors exactly.
This certifies algebraic H1 classes, not geometric cusp inclusions.
"""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
P329=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
P421=ROOT/"certificados/borromean_stage421_cyclic_peripheral_symmetry.json"
OUT=ROOT/"certificados/borromean_stage424_abelianization_peripheral_images.json"

def exponent_vector(word,gens):
    pos={g:i for i,g in enumerate(gens)}
    out=[0]*len(gens)
    for g,e in word:
        assert g in pos and e in (-1,1),(g,e)
        out[pos[g]]+=e
    return out

def main():
    a=json.loads(P329.read_text())
    b=json.loads(P421.read_text())
    gens=a["target_presentation"]["generators"]
    rels=a["target_presentation"]["relators"]
    matrix=[exponent_vector(w,gens) for w in rels.values()]
    assert len(matrix)==3 and all(row==[0,0,0] for row in matrix)
    assert a["free_group_automorphism"]["phi_psi_are_mutual_inverses"]
    pairs=b["cyclically_transported_peripheral_pair_candidates"]
    results=[]
    for pair in pairs:
        mer=pair["meridian"]
        lon=pair["longitude"]
        assert len(mer)==1 and mer[0] in (1,2,3)
        mvec=[int(i==mer[0]-1) for i in range(3)]
        lvec=exponent_vector([(f"m{abs(i)}",1 if i>0 else -1) for i in lon],gens)
        assert mvec[mer[0]-1]==1 and sum(mvec)==1
        assert lvec==[0,0,0],(pair,lvec)
        results.append({
          "component_label":pair["component_label"],
          "pair_status_from_stage421":pair["status"],
          "meridian_word":mer,
          "meridian_h1_coordinates":mvec,
          "longitude_word":lon,
          "longitude_h1_coordinates":lvec,
          "meridian_is_primitive_in_H1":True,
          "longitude_is_zero_in_H1":True
        })
    payload={
      "stage":424,
      "status":"abelianization_and_candidate_peripheral_homology_images_certified",
      "presentation_source":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
      "peripheral_candidate_source":"certificados/borromean_stage421_cyclic_peripheral_symmetry.json",
      "generators":gens,
      "relator_exponent_sum_matrix":matrix,
      "relator_matrix_rank":0,
      "abelianization":"Z^3",
      "basis_classes":{"m1":[1,0,0],"m2":[0,1,0],"m3":[0,0,1]},
      "candidate_pair_homology_images":results,
      "checks":{
        "three_relator_exponent_vectors_zero":True,
        "abelianization_free_rank_three":True,
        "three_meridian_classes_form_standard_basis":True,
        "all_candidate_longitudes_have_zero_exponent_vector":True,
        "all_candidate_meridians_are_primitive":True
      },
      "interpretation":"At the presentation level, the three candidate meridians map to the standard basis of H1=Z^3 and all three candidate longitude words map to zero. This agrees with the expected homological behavior of preferred longitudes in a three-component algebraically split link, but does not identify the geometric cusp inclusions or prove the zero-linking normalization independently.",
      "limitations":[
        "No cellular chain map from each cusp link into the compact core is computed in this stage.",
        "The meridian and longitude candidates for components 2 and 3 remain algebraically transported, not independently geometrically marked.",
        "Vanishing in H1 alone does not distinguish a preferred longitude from other null-homologous peripheral slopes.",
        "No ambient path to the diagrammatic Wirtinger basepoint is constructed."
      ],
      "verifier":"scripts/borromean_stage424_abelianization_peripheral_images.py"
    }
    OUT.write_text(json.dumps(payload,indent=2)+"\n")
    print("Relator exponent-sum matrix:",matrix)
    print("Abelianization: Z^3")
    for x in results:
        print("component",x["component_label"],
              "meridian H1 =",x["meridian_h1_coordinates"],
              "longitude H1 =",x["longitude_h1_coordinates"])
    print("Stage 424: PASS")

if __name__=="__main__":main()

# Stage 424 reproducibility check: all calculations use integer exponent sums.
