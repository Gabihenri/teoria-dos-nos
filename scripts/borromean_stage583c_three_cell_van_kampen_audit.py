#!/usr/bin/env python3
"""Stage 583-C: three-cell van Kampen audit of all complete-S4 survivors.

Also re-audits Stage 571's forward test and records an inverse-map formula
error in that historical script. The corrected conclusion is forward-only:
zero candidates pass the exact bounded normal-closure test.
"""
import hashlib, itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
S582=ROOT/"stage582_artifact/borromean_stage582_s4_conjugated_candidate_filter.json"
S583=ROOT/"stage583_artifact/borromean_stage583_complete_s4_survivor_test.json"
S583A=ROOT/"stage583a_artifact/borromean_stage583a_stallings_basis_audit.json"
BASE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUT=ROOT/"certificados/borromean_stage583c_three_cell_van_kampen_audit.json"
EXPECTED_AUTOS=(198,198,198)
ALPHABET=(1,-1,2,-2,3,-3)


def red(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)

def inv(word): return tuple(-x for x in reversed(word))
def mul(*words): return red(x for word in words for x in word)

def words_ball(radius=2):
    out=[()]
    for n in range(1,radius+1):
        for w in itertools.product(ALPHABET,repeat=n):
            if all(w[i]!=-w[i+1] for i in range(n-1)): out.append(w)
    return out

def parse_relator(items):
    labels={"m1":1,"m2":2,"m3":3}
    return red(labels[g]*int(e) for g,e in items)

def substitute(word,images):
    return red(x for letter in word
               for x in (images[abs(letter)] if letter>0 else inv(images[abs(letter)])))

def candidate_images(signs,conjugators):
    return {i:mul(conjugators[i-1],(signs[i-1]*(i%3+1),),inv(conjugators[i-1]))
            for i in (1,2,3)}

def build_cells(relators,ball):
    cells=[]
    for ri,r in enumerate(relators,1):
        for c in ball:
            for orientation in (1,-1):
                base=r if orientation==1 else inv(r)
                cells.append((mul(c,base,inv(c)),
                    {"relator":f"R{ri}","orientation":orientation,"conjugator":list(c)}))
    return cells

def build_two_cell_dictionary(cells):
    d={}
    for w,witness in cells: d.setdefault(w,[witness])
    for w1,c1 in cells:
        for w2,c2 in cells:
            d.setdefault(mul(w1,w2),[c1,c2])
    return d

def membership_up_to_three(word,cells,d2):
    if word in d2: return True,d2[word]
    for cell_word,cell_witness in cells:
        remainder=mul(word,inv(cell_word))
        if remainder in d2: return True,d2[remainder]+[cell_witness]
    return False,None

def self_test_inverse_formula_bug():
    # phi(x1)=x1*x2*x1^-1, phi(x2)=x3, phi(x3)=x1 is an automorphism.
    images={1:(1,2,-1),2:(3,),3:(1,)}
    true_inverse={1:(3,),2:(-3,1,3),3:(2,)}
    for i in (1,2,3):
        assert substitute(images[i],true_inverse)==(i,)
        assert substitute(true_inverse[i],images)==(i,)
    # Historical Stage 571 computed phi(w1), not phi^{-1}(w1).
    phi_w=substitute((1,),images)
    old_inverse_x2=mul(inv(phi_w),(1,),phi_w)
    assert old_inverse_x2!=true_inverse[2]
    return {"test_automorphism_images":{str(k):list(v) for k,v in images.items()},
            "correct_inverse_images":{str(k):list(v) for k,v in true_inverse.items()},
            "stage571_old_formula_inverse_x2":list(old_inverse_x2),
            "old_formula_is_incorrect":True}

def main():
    raw582=S582.read_bytes(); s582=json.loads(raw582)
    s583=json.loads(S583.read_text()); s583a=json.loads(S583A.read_text())
    base=json.loads(BASE.read_text())
    assert s582["stage"]==582 and s583["stage"]==583 and s583a["stage"]=="583-A"
    assert s583["status"]=="complete_S4_family_test_completed_for_stage582_survivors"
    assert s583["summary"]["additional_representation_tests_performed"]==19160*3167
    assert hashlib.sha256(raw582).hexdigest()==s583a["input_sha256"]
    relators=[parse_relator(base["target_presentation"]["relators"][f"R{i}"]) for i in (1,2,3)]
    ball=words_ball(2); cells=build_cells(relators,ball); d2=build_two_cell_dictionary(cells)
    assert len(ball)==37 and len(cells)==222 and len(d2)==49279

    # Re-audit all Stage 571 forward maps. No inverse formula is used here.
    stage571_forward_tested=0; stage571_forward_pass=0
    for part in s582["per_sign_pattern"]:
        signs=tuple(part["signs"])
        for ws in itertools.product(ball,repeat=3):
            images=candidate_images(signs,ws)
            mapped=[substitute(r,images) for r in relators]
            stage571_forward_tested+=1
            if all(w in d2 for w in mapped): stage571_forward_pass+=1
    assert stage571_forward_tested==151959 and stage571_forward_pass==0

    inverse_audit=self_test_inverse_formula_bug()
    per=[]; total_candidates=0; total_relator_images=0
    total_free_autos=0; total_memberships=[0,0,0]
    total_all_three=0; mask_total={}
    for k,part in enumerate(s583["per_sign_pattern"]):
        signs=tuple(part["signs"])
        original=s582["per_sign_pattern"][k]["survivor_generator_conjugators"]
        index_by_candidate={tuple(tuple(w) for w in ws):i for i,ws in enumerate(original)}
        survivor_indices=[]
        for ws in part["survivor_generator_conjugators"]:
            key=tuple(tuple(w) for w in ws)
            assert key in index_by_candidate
            survivor_indices.append(index_by_candidate[key])
        assert len(survivor_indices)==228
        auto_indices=set(s583a["per_sign_pattern"][k]["automorphism_candidate_indices"])
        free_auto_survivors=sum(i in auto_indices for i in survivor_indices)
        assert free_auto_survivors==EXPECTED_AUTOS[k]

        masks={}; relator_counts=[0,0,0]; examples={}
        for idx in survivor_indices:
            ws=original[idx]; images=candidate_images(signs,ws)
            mapped=[substitute(r,images) for r in relators]
            outcomes=[]; witnesses=[]
            for j,w in enumerate(mapped):
                ok,wit=membership_up_to_three(w,cells,d2)
                outcomes.append(ok); witnesses.append(wit)
                relator_counts[j]+=int(ok)
                if ok and str(j+1) not in examples:
                    examples[str(j+1)]={"candidate_index_in_stage582":idx,
                      "relator_image":list(w),"van_kampen_cells":wit}
            mask="".join("1" if x else "0" for x in outcomes)
            masks[mask]=masks.get(mask,0)+1
            total_relator_images+=3
            total_all_three+=int(all(outcomes))
        total_candidates+=len(survivor_indices)
        total_free_autos+=free_auto_survivors
        total_relator_images_count=relator_counts
        for j,v in enumerate(relator_counts): total_memberships[j]+=v
        per.append({"signs":list(signs),"complete_S4_survivors":len(survivor_indices),
          "also_automorphisms_of_F3":free_auto_survivors,
          "not_automorphisms_of_F3":len(survivor_indices)-free_auto_survivors,
          "relator_memberships_individually_within_three_cells":dict(zip(("R1","R2","R3"),relator_counts)),
          "membership_mask_histogram":masks,
          "examples_of_individual_relator_fillings":examples,
          "candidates_passing_all_three_relator_tests":sum(v for m,v in masks.items() if m=="111")})

    assert total_candidates==684 and total_free_autos==594
    assert total_relator_images==2052 and total_all_three==0
    assert total_memberships==[213,213,213]
    payload={"stage":"583-C","status":"complete_three_cell_bounded_van_kampen_test_no_candidate",
      "inputs":["Stage 582 archived candidate list","Stage 583 complete S4 certificate",
                "Stage 583-A Stallings certificate","Stage 329 explicit Wirtinger relators"],
      "search":{"candidate_family":"m_i -> w_i*m_(i+1)^(epsilon_i)*w_i^-1",
        "generator_conjugator_radius":2,"generator_conjugators_per_generator":37,
        "normal_closure_cell_conjugator_radius":2,"oriented_conjugate_cells":len(cells),
        "distinct_words_with_one_or_two_cells":len(d2),"maximum_van_kampen_cells":3,
        "three_cell_membership_method":"For each target word W, test W in the exact one/two-cell dictionary; otherwise test W*c^-1 for every allowed final cell c.",
        "complete_S4_survivors_tested":total_candidates,"relator_images_tested":total_relator_images},
      "summary":{"complete_S4_survivors":total_candidates,
        "also_automorphisms_of_F3":total_free_autos,
        "not_automorphisms_of_F3":total_candidates-total_free_autos,
        "relator_images_in_bounded_normal_closure":{"R1":total_memberships[0],"R2":total_memberships[1],"R3":total_memberships[2]},
        "candidates_with_all_three_relators_in_bounded_normal_closure":total_all_three,
        "bounded_test_excludes_descent_for_all_684_candidates":True,
        "full_normal_closure_membership_decided":False},
      "per_sign_pattern":per,
      "stage571_methodological_audit":{"forward_candidates_retested":stage571_forward_tested,
        "candidates_passing_forward_two_cell_test":stage571_forward_pass,
        "inverse_map_formula_audit":inverse_audit,
        "interpretation":"The historical Stage 571 inverse_map used phi(w_i) where the inverse equation requires phi^{-1}(w_i). Its inverse-side test is therefore not reliable. The independently re-run forward test has zero passing candidates across all 151,959 maps, so the two-cell negative result is supported by the forward obstruction alone."},
      "limitations":["The test covers only the 684 complete-S4 survivors from the Stage 582 radius-two family.",
        "Cell conjugators have reduced length at most 2 and fillings use at most 3 conjugate relator cells.",
        "Failure to find a filling in this finite search is not proof of non-membership in the full normal closure.",
        "No arbitrary automorphism classification, peripheral-pair transport, or geometric homeomorphism is established."],
      "next":"Increase the van Kampen cell budget or conjugator radius with exact pruning, and separately derive correct inverse maps for the 594 free-group automorphisms if a forward candidate ever passes."}
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload["summary"],indent=2))
    print(json.dumps(payload["stage571_methodological_audit"],indent=2))

if __name__=="__main__": main()
