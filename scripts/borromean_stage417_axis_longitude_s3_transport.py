#!/usr/bin/env python3
"""Stage 417: exact H1 obstruction audit for axis-longitude transport by S3."""
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
P411=ROOT/"certificados/borromean_stage411_axis_longitude_peripheral_marking.json"
P414=ROOT/"certificados/borromean_stage414_signed_permutation_automorphisms.json"
OUT=ROOT/"certificados/borromean_stage417_axis_longitude_s3_transport.json"

def reduce_word(w):
    out=[]
    for x in w:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return out

def inverse(w): return [-x for x in reversed(w)]

def substitute(w, images):
    out=[]
    for x in w:
        out.extend(images[abs(x)] if x>0 else inverse(images[abs(x)]))
    return reduce_word(out)

def abelianize(w):
    v=[0,0,0]
    for x in w: v[abs(x)-1]+=1 if x>0 else -1
    return v

def main():
    a=json.loads(P411.read_text())
    b=json.loads(P414.read_text())
    assert a["stage"]==411 and b["stage"]==414
    h= a["original_axis_translation"]["abelianization"]
    assert h==[1,1,1]
    words={k:v["candidate_longitude_word_in_m_basis"]
           for k,v in a["cyclic_component_markings"].items()}
    assert words=={"1":[1,2,-3],"2":[2,3,-1],"3":[3,1,-2]}
    autos=b["accepted_automorphisms"]
    assert len(autos)==6
    rows=[]
    for auto in autos:
        images={i+1:auto["images"][f"m{i+1}"] for i in range(3)}
        for marking,word in words.items():
            image= substitute(word,images)
            vec=abelianize(image)
            rows.append({
              "automorphism_permutation":auto["permutation"],
              "automorphism_signs":auto["signs"],
              "source_cyclic_marking":marking,
              "source_axis_longitude_word":word,
              "image_word_free_reduced":image,
              "image_homology_vector":vec,
              "equals_original_axis_translation_vector":vec==h,
              "equals_inverse_original_axis_translation_vector":vec==[-x for x in h],
            })
    assert len(rows)==18
    assert all(not x["equals_original_axis_translation_vector"] and
               not x["equals_inverse_original_axis_translation_vector"] for x in rows)
    # Under the even permutations the single negative coordinate is permuted;
    # under odd permutations all signs reverse, giving two negative coordinates.
    for row in rows:
        vec=row["image_homology_vector"]
        assert sorted(vec)==[-1,1,1] or sorted(vec)==[-1,-1,1]
    payload={
      "stage":417,
      "status":"completed_exact_h1_peripheral_transport_obstruction",
      "inputs":[
       "certificados/borromean_stage411_axis_longitude_peripheral_marking.json",
       "certificados/borromean_stage414_signed_permutation_automorphisms.json"
      ],
      "original_axis_translation":{
       "word_in_wirtinger_basis":a["original_axis_translation"]["word_in_wirtinger_basis"],
       "abelianization":h
      },
      "candidate_axis_longitudes":words,
      "automorphism_group":{"name":"S3","order":6},
      "tests":{
       "automorphisms":len(autos),
       "cyclic_markings":len(words),
       "transported_longitude_cases":len(rows),
       "matches_original_axis_translation_homology":sum(x["equals_original_axis_translation_vector"] for x in rows),
       "matches_inverse_original_axis_translation_homology":sum(x["equals_inverse_original_axis_translation_vector"] for x in rows)
      },
      "rows":rows,
      "checks":{
       "all_six_stage414_automorphisms_used":True,
       "all_three_stage411_cyclic_markings_used":True,
       "all_18_transports_computed_exactly":len(rows)==18,
       "none_matches_original_axis_homology":all(not x["equals_original_axis_translation_vector"] for x in rows),
       "none_matches_inverse_axis_homology":all(not x["equals_inverse_original_axis_translation_vector"] for x in rows),
       "abelianization_vectors_have_one_or_two_negative_coordinates":all(sorted(x["image_homology_vector"]) in ([-1,1,1],[-1,-1,1]) for x in rows)
      },
      "conclusion":"No one of the six certified S3 signed-permutation automorphisms transports any of the three Stage 411 candidate axis-longitude words to the original axis translation class, even up to inversion, because their H1 vectors never equal (1,1,1) or (-1,-1,-1). This is a rigorous obstruction for this six-element subgroup and these three marked candidate words.",
      "limitations":[
       "The obstruction is restricted to the six automorphisms classified in Stage 414 and the three explicit Stage 411 cyclic markings.",
       "It does not exclude other automorphisms of the Borromean group outside that subgroup.",
       "It is an H1 obstruction; it does not classify based-word conjugacy or full peripheral systems.",
       "It does not compare the unfilled four-component exterior groups or establish ambient isotopy."
      ],
      "verifier":"scripts/borromean_stage417_axis_longitude_s3_transport.py"
    }
    assert all(payload["checks"].values())
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\\n")
    print("Automorphisms tested: 6")
    print("Cyclic markings tested: 3")
    print("Exact longitude transports: 18")
    print("Matches to original/inverse axis H1 class: 0")
    print("Stage 417: PASS")

if __name__=="__main__": main()
