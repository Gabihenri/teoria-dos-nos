#!/usr/bin/env python3
"""Stage 583-D: exact meet-in-the-middle van Kampen search through four cells.

For each of the 684 complete-S4 survivors, test each of its three relator
images against products of at most four conjugates of the defining relators.
Each cell conjugator is reduced length <=2. The search is exhaustive within
that finite cell set: every word with <=4 cells splits into two blocks of
<=2 cells, both indexed in the exact pair dictionary.
"""
import hashlib, itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
S582=ROOT/"stage582_artifact/borromean_stage582_s4_conjugated_candidate_filter.json"
S583=ROOT/"stage583_artifact/borromean_stage583_complete_s4_survivor_test.json"
S583A=ROOT/"stage583a_artifact/borromean_stage583a_stallings_basis_audit.json"
BASE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUT=ROOT/"certificados/borromean_stage583d_four_cell_van_kampen_audit.json"
EXPECTED_AUTOS=(198,198,198)
ALPHABET=(1,-1,2,-2,3,-3)

def red(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)

def inv(word): return tuple(-x for x in reversed(word))
def mul(a,b): return red((*a,*b))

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
    out=[]
    for x in word: out.extend(images[abs(x)] if x>0 else inv(images[abs(x)]))
    return red(out)

def candidate_images(signs,conjugators):
    return {i:mul(mul(conjugators[i-1],(signs[i-1]*(i%3+1),)),inv(conjugators[i-1]))
            for i in (1,2,3)}

def build_pair_dictionary(relators,ball):
    # Include the empty product, all one-cell products and all ordered
    # two-cell products. Retain one explicit witness for every reduced word.
    cells=[]
    for ri,r in enumerate(relators,1):
        for c in ball:
            for orientation in (1,-1):
                base=r if orientation==1 else inv(r)
                cells.append((mul(mul(c,base),inv(c)),
                    {"relator":f"R{ri}","orientation":orientation,"conjugator":list(c)}))
    d={():[]}
    for w,wit in cells: d.setdefault(w,[wit])
    entries=list(d.items())
    for w1,c1 in entries:
        for w2,c2 in entries:
            d.setdefault(mul(w1,w2),c1+c2)
    return cells,d

def membership_up_to_four(word,pair_dict):
    # W=A*B with A and B each a product of at most two cells.
    # For each A, B=A^-1*W is uniquely determined and looked up exactly.
    for a,wa in pair_dict.items():
        b=mul(inv(a),word)
        wb=pair_dict.get(b)
        if wb is not None:
            return True,wa+wb
    return False,None

def main():
    raw582=S582.read_bytes()
    s582=json.loads(raw582)
    s583=json.loads(S583.read_text())
    s583a=json.loads(S583A.read_text())
    base=json.loads(BASE.read_text())
    assert s582["stage"]==582 and s583["stage"]==583 and s583a["stage"]=="583-A"
    assert s583["status"]=="complete_S4_family_test_completed_for_stage582_survivors"
    assert s583["summary"]["additional_representation_tests_performed"]==19160*3167
    assert hashlib.sha256(raw582).hexdigest()==s583a["input_sha256"]

    relators=[parse_relator(base["target_presentation"]["relators"][f"R{i}"]) for i in (1,2,3)]
    ball=words_ball(2)
    cells,pairs=build_pair_dictionary(relators,ball)
    assert len(ball)==37 and len(cells)==222
    assert len(pairs)==49279, f"unexpected pair dictionary size: {len(pairs)}"

    per=[]; total_candidates=0; total_autos=0
    total_images=0; total_passes=[0,0,0]; total_all_three=0
    total_membership_checks=0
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
        auto_survivors=sum(i in auto_indices for i in survivor_indices)
        assert auto_survivors==EXPECTED_AUTOS[k]

        masks={}; rel_counts=[0,0,0]; first_witnesses={}
        for idx in survivor_indices:
            conjugators=original[idx]
            images=candidate_images(signs,conjugators)
            mapped=[substitute(r,images) for r in relators]
            outcomes=[]
            for j,w in enumerate(mapped):
                total_membership_checks+=1
                ok,witness=membership_up_to_four(w,pairs)
                outcomes.append(ok)
                rel_counts[j]+=int(ok)
                if ok and str(j+1) not in first_witnesses:
                    first_witnesses[str(j+1)]={
                        "candidate_index_in_stage582":idx,
                        "relator_image":list(w),
                        "van_kampen_cells":witness,
                        "cell_count":len(witness)
                    }
            mask="".join("1" if x else "0" for x in outcomes)
            masks[mask]=masks.get(mask,0)+1
            total_images+=3
            total_all_three+=int(all(outcomes))
        total_candidates+=len(survivor_indices)
        total_autos+=auto_survivors
        for j,n in enumerate(rel_counts): total_passes[j]+=n
        per.append({
            "signs":list(signs),
            "complete_S4_survivors":len(survivor_indices),
            "also_automorphisms_of_F3":auto_survivors,
            "relator_images_in_normal_closure_within_four_cells":dict(zip(("R1","R2","R3"),rel_counts)),
            "membership_mask_histogram":masks,
            "first_explicit_fillings":first_witnesses,
            "candidates_passing_all_three_relator_tests":masks.get("111",0)
        })

    assert total_candidates==684 and total_autos==594
    assert total_images==2052 and total_membership_checks==2052
    payload={
      "stage":"583-D",
      "status":"complete_four_cell_bounded_van_kampen_meet_in_middle",
      "method":"Exact meet-in-the-middle: construct the dictionary D of all reduced products of zero, one, or two allowed conjugate relator cells. For each target W, test W=A*B by iterating every A in D and looking up B=A^-1*W in D. This covers every ordered product of at most four cells.",
      "search":{
        "candidate_family":"m_i -> w_i*m_(i+1)^(epsilon_i)*w_i^-1",
        "generator_conjugator_radius":2,
        "generator_conjugators_per_generator":37,
        "cell_conjugator_radius":2,
        "oriented_conjugate_cells":len(cells),
        "distinct_reduced_words_in_zero_to_two_cell_dictionary":len(pairs),
        "maximum_van_kampen_cells":4,
        "meet_in_middle_dictionary_probes":total_membership_checks*len(pairs),
        "candidate_relator_images_tested":total_images
      },
      "summary":{
        "complete_S4_survivors":total_candidates,
        "also_automorphisms_of_F3":total_autos,
        "not_automorphisms_of_F3":total_candidates-total_autos,
        "relator_images_in_bounded_normal_closure":{
          "R1":total_passes[0],"R2":total_passes[1],"R3":total_passes[2]},
        "candidates_with_all_three_relators_in_bounded_normal_closure":total_all_three,
        "full_normal_closure_membership_decided":False
      },
      "per_sign_pattern":per,
      "limitations":[
        "The test covers only the 684 complete-S4 survivors from the Stage 582 radius-two family.",
        "Cell conjugators have reduced length at most two; products use at most four conjugate relator cells.",
        "Failure to find a filling in this finite search is not proof of non-membership in the full normal closure.",
        "The test does not classify arbitrary automorphisms of the Borromean group or establish peripheral transport or a geometric homeomorphism."
      ],
      "next":"If any candidate passes all three relators, derive and verify its inverse and peripheral action. Otherwise enlarge the cell-conjugator radius or use certified stronger normal-closure methods."
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload["summary"],indent=2))
    print("pair dictionary:",len(pairs),"membership probes:",total_membership_checks*len(pairs))

if __name__=="__main__": main()
