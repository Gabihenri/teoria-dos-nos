#!/usr/bin/env python3
"""Stage 421: audit cyclic symmetry and its algebraic transport of one peripheral pair.

This is an algebraic symmetry audit of the certified three-meridian Wirtinger
presentation. It does not identify all three algebraic pairs with geometrically
based peripheral systems in the semisimplicial model.
"""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUTPUT=ROOT/"certificados/borromean_stage421_cyclic_peripheral_symmetry.json"

def red(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)

def inv(word):
    return tuple(-x for x in reversed(word))

def substitute(word, images):
    out=[]
    for x in word:
        out.extend(images[abs(x)] if x>0 else inv(images[abs(x)]))
    return red(out)

def cyclic_targets(word):
    targets=set()
    for base in (word,inv(word)):
        for k in range(len(base)):
            targets.add(base[k:]+base[:k])
    return targets

def main():
    source=json.loads(SOURCE.read_text(encoding="utf-8"))
    labels={"m1":1,"m2":2,"m3":3}
    relators=[
        red([labels[g]*int(e) for g,e in source["target_presentation"]["relators"][name]])
        for name in ("R1","R2","R3")
    ]
    lambda1=red([
        labels[g]*int(e)
        for g,e in source["peripheral_images"]["preferred_lambda_1"]
    ])
    assert lambda1==(-3,2,3,-2)

    actions=[]
    for shift in (0,1,2):
        images={i:((i+shift-1)%3+1,) for i in (1,2,3)}
        inverse_images={((i+shift-1)%3+1):(i,) for i in (1,2,3)}
        mapped_relators=[substitute(r,images) for r in relators]
        matches=[
            [j+1 for j,r in enumerate(relators) if w in cyclic_targets(r)]
            for w in mapped_relators
        ]
        # Verify the inverse permutation undoes the generator map.
        inverse_check=all(
            substitute(images[i],inverse_images)==(i,) and
            substitute(inverse_images[i],images)==(i,)
            for i in (1,2,3)
        )
        lambda_image=substitute(lambda1,images)
        actions.append({
            "cyclic_shift":shift,
            "generator_images":{f"m{i}":list(images[i]) for i in (1,2,3)},
            "relator_matches":matches,
            "relators_preserved_bijectively":(
                all(len(row)==1 for row in matches) and
                len({row[0] for row in matches})==3
            ),
            "inverse_permutation_verified":inverse_check,
            "transported_candidate_longitude":list(lambda_image)
        })

    candidate_pairs=[
        {"component_label":"1","meridian":[1],"longitude":list(lambda1),"status":"source_marked_pair"},
        {"component_label":"2","meridian":[2],"longitude":list(substitute(lambda1,{1:(2,),2:(3,),3:(1,)})),"status":"cyclic_algebraic_candidate"},
        {"component_label":"3","meridian":[3],"longitude":list(substitute(lambda1,{1:(3,),2:(1,),3:(2,)})),"status":"cyclic_algebraic_candidate"}
    ]
    checks={
        "three_relators_loaded_from_stage329":len(relators)==3,
        "cyclic_shift_one_preserves_relators":actions[1]["relators_preserved_bijectively"],
        "cyclic_shift_two_preserves_relators":actions[2]["relators_preserved_bijectively"],
        "all_cyclic_maps_have_explicit_inverse":all(a["inverse_permutation_verified"] for a in actions),
        "all_actions_preserve_relator_set_bijectively":all(a["relators_preserved_bijectively"] for a in actions),
        "candidate_longitudes_are_four_letter_reduced_words":all(len(p["longitude"])==4 for p in candidate_pairs)
    }
    payload={
      "stage":421,
      "status":"completed_cyclic_algebraic_symmetry_audit",
      "source_certificate":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
      "source_meridian":"m1",
      "source_preferred_longitude":list(lambda1),
      "actions":actions,
      "cyclically_transported_peripheral_pair_candidates":candidate_pairs,
      "checks":checks,
      "interpretation":"The cyclic permutations m1->m2->m3->m1 and its square define explicit automorphisms of the displayed Wirtinger presentation: they permute R1,R2,R3 up to cyclic conjugacy and transport the marked algebraic pair (m1,lambda1) to two further algebraic candidate pairs. This is a presentation-level consequence of cyclic symmetry, not a proof that the three pairs have been independently marked by the three geometric cusp tori in the semisimplicial model.",
      "limitations":[
        "Only the original strand-cusp pair has a certified geometric transport into the semisimplicial based pi1.",
        "The cyclically transported pairs are algebraic candidates; no ambient isotopy or based path carrying the geometric cusp tori to these pairs is constructed here.",
        "The calculation does not independently verify preferred-longitude normalization for components 2 and 3 from their geometric zero-linking condition.",
        "No complete peripheral-system classification or extension theorem for exterior homeomorphisms is established."
      ],
      "verifier":"scripts/borromean_stage421_cyclic_peripheral_symmetry.py"
    }
    assert all(checks.values())
    OUTPUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("Cyclic actions preserving relator set: 3/3")
    print("Explicit inverse permutations: 3/3")
    print("Algebraic peripheral-pair candidates: 3")
    print("Geometric marking of components 2 and 3: OPEN")
    print("Stage 421: PASS")

if __name__=="__main__":
    main()
