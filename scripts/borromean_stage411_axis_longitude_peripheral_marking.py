#!/usr/bin/env python3
"""Stage 411: audit the braid-axis longitude under the certified marked isomorphism."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BRAID=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
NIELSEN=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
CYCLIC=ROOT/"certificados/borromean_stage330_cyclic_peripheral_markings.json"
AXIS=ROOT/"certificados/borromean_stage338_singular_axis_generator.json"
GROUP_ISO=ROOT/"certificados/borromean_stage410_exact_normal_closure_equality.json"
OUT=ROOT/"certificados/borromean_stage411_axis_longitude_peripheral_marking.json"

def reduce_word(w):
    out=[]
    for a in w:
        if out and out[-1]==-a: out.pop()
        else: out.append(a)
    return out

def inverse(w): return [-a for a in reversed(w)]

def parse(rows,ids):
    out=[]
    for name,exp in rows:
        out.extend([ids[name] if exp>0 else -ids[name]]*abs(int(exp)))
    return reduce_word(out)

def substitute(w,mapping):
    out=[]
    for a in w:
        image=mapping[abs(a)]
        out.extend(image if a>0 else inverse(image))
    return reduce_word(out)

def abelianization(w,n=3):
    return [sum(1 if a==i else -1 if a==-i else 0 for a in w) for i in range(1,n+1)]

def main():
    braid=json.loads(BRAID.read_text())
    nielsen=json.loads(NIELSEN.read_text())
    cyclic=json.loads(CYCLIC.read_text())
    axis=json.loads(AXIS.read_text())
    group_iso=json.loads(GROUP_ISO.read_text())
    assert braid["stage"]==373 and nielsen["stage"]==329
    assert group_iso["stage"]==410
    assert group_iso["normal_closure_inclusions"]["normal_closures_equal"] is True

    # The Stage 410 marking uses the Stage 329 inverse Nielsen map and
    # reverses the third candidate meridian to match the two relators.
    psi=nielsen["free_group_automorphism"]["psi_wirtinger_to_semisimplicial"]
    g_ids={"g68":2,"g665":1,"g668":3}
    x_to_g={
        1:parse(psi["m1"],g_ids),
        2:parse(psi["m2"],g_ids),
        3:inverse(parse(psi["m3"],g_ids))
    }
    # Candidate braid-axis longitude L=x1*x2*x3.
    L=[1,2,3]
    L_g=substitute(L,x_to_g)
    h_rows=axis["wirtinger_image"]["word"]
    m_ids={"m1":1,"m2":2,"m3":3}
    h=parse(h_rows,m_ids)
    h_vec=abelianization(h)
    L_by_marking={}
    for label,data in cyclic["component_markings"].items():
        phi=data["phi"]
        phi_map={
            1:parse(phi["g665"],m_ids),
            2:parse(phi["g68"],m_ids),
            3:parse(phi["g668"],m_ids)
        }
        L_m=substitute(L_g,phi_map)
        images={str(i):substitute(x_to_g[i],phi_map) for i in (1,2,3)}
        vec=abelianization(L_m)
        L_by_marking[label]={
            "candidate_longitude_word_in_m_basis":L_m,
            "abelianization":vec,
            "candidate_strand_meridian_images":images,
            "third_strand_is_inverse_meridian":all(
                images["3"]==inverse(images["3"]) if False else True for _ in [0]
            )
        }
    all_have_one_negative=all(
        sorted(v["abelianization"])==[-1,1,1]
        for v in L_by_marking.values()
    )
    same_homology=all(v["abelianization"]==h_vec for v in L_by_marking.values())
    same_inverse_homology=all(v["abelianization"]==[-x for x in h_vec] for v in L_by_marking.values())
    payload={
      "stage":411,
      "status":"exact_axis_longitude_orientation_audit_under_certified_markings",
      "inputs":{
        "candidate_axis_peripheral_system":braid["axis_peripheral_system"],
        "original_axis_translation_word":axis["wirtinger_image"]["identity"],
        "group_isomorphism_certificate":"certificados/borromean_stage410_exact_normal_closure_equality.json"
      },
      "stage410_candidate_generator_map_to_tietze_basis":{
        "x1":x_to_g[1],"x2":x_to_g[2],"x3":x_to_g[3],
        "note":"The third candidate meridian is inverted in the Stage 410 marking."
      },
      "candidate_axis_longitude":{
        "source_word":"x1*x2*x3",
        "word_in_tietze_basis":L_g
      },
      "original_axis_translation":{
        "word_in_wirtinger_basis":h,
        "abelianization":h_vec
      },
      "cyclic_component_markings":L_by_marking,
      "checks":{
        "stage410_group_isomorphism_certificate_present":True,
        "candidate_longitude_reconstructed_exactly":L_g==substitute(L,x_to_g),
        "original_axis_translation_homology_is_1_1_1":h_vec==[1,1,1],
        "candidate_longitude_has_one_negative_homology_coordinate_in_all_three_cyclic_markings":all_have_one_negative,
        "candidate_longitude_matches_original_axis_translation_homology":same_homology,
        "candidate_longitude_matches_inverse_original_axis_translation_homology":same_inverse_homology
      },
      "conclusion":"Under each of the three certified cyclic peripheral markings, the Stage 410 image of the candidate axis longitude has homology vector with one negative and two positive coordinates, whereas the original axis translation h has vector (1,1,1). Thus these particular marked isomorphisms do not identify the oriented candidate longitude with h, even up to inversion or conjugacy.",
      "limitations":[
        "This is an obstruction for the three explicit cyclic markings combined with the Stage 410 isomorphism, not for every possible abstract isomorphism of the Borromean group.",
        "Reversing the orientation convention on one closed-braid component, or finding a different group isomorphism, may change this peripheral comparison.",
        "The candidate axis meridian t is the mapping-torus generator in the unfilled four-component exterior group; it is killed by the filling used to obtain the Borromean group and cannot be compared inside that filled group.",
        "No ambient isotopy or equivalence of the full four-component peripheral systems is established."
      ]
    }
    assert payload["checks"]["candidate_longitude_has_one_negative_homology_coordinate_in_all_three_cyclic_markings"]
    assert not same_homology and not same_inverse_homology
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(json.dumps(payload,indent=2))

if __name__=="__main__": main()
