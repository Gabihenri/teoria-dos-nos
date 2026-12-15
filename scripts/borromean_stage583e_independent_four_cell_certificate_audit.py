#!/usr/bin/env python3
"""Independent Stage 583-E audit of Stage 583-D's partition and witnesses."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
S582=ROOT/"stage582_artifact/borromean_stage582_s4_conjugated_candidate_filter.json"
S583=ROOT/"stage583_artifact/borromean_stage583_complete_s4_survivor_test.json"
S583A=ROOT/"stage583a_artifact/borromean_stage583a_stallings_basis_audit.json"
S583D=ROOT/"stage583d_artifact/borromean_stage583d_four_cell_van_kampen_audit.json"
BASE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUT=ROOT/"certificados/borromean_stage583e_independent_four_cell_certificate_audit.json"

def red(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)

def inv(word): return tuple(-x for x in reversed(word))
def mul(a,b): return red((*a,*b))

def parse_relator(items):
    labels={"m1":1,"m2":2,"m3":3}
    return red(labels[g]*int(e) for g,e in items)

def substitute(word,images):
    out=[]
    for x in word:
        out.extend(images[abs(x)] if x>0 else inv(images[abs(x)]))
    return red(out)

def candidate_images(signs,conjugators):
    return {i:mul(mul(tuple(conjugators[i-1]),(signs[i-1]*(i%3+1),)),
                  inv(tuple(conjugators[i-1]))) for i in (1,2,3)}

def witness_word(cells,relators):
    result=()
    for cell in cells:
        assert cell["relator"] in relators
        assert cell["orientation"] in (-1,1)
        c=tuple(cell["conjugator"])
        assert len(c)<=2
        r=relators[cell["relator"]]
        if cell["orientation"]==-1: r=inv(r)
        result=mul(result,mul(mul(c,r),inv(c)))
    return result

def main():
    s582=json.loads(S582.read_text())
    s583=json.loads(S583.read_text())
    s583a=json.loads(S583A.read_text())
    s583d=json.loads(S583D.read_text())
    base=json.loads(BASE.read_text())
    assert s582["stage"]==582 and s583["stage"]==583
    assert s583a["stage"]=="583-A" and s583d["stage"]=="583-D"
    assert s583d["status"]=="complete_four_cell_bounded_van_kampen_meet_in_middle"

    relators={f"R{i}":parse_relator(base["target_presentation"]["relators"][f"R{i}"])
              for i in (1,2,3)}
    expected_masks=[
        {"101":15,"100":183,"000":30},
        {"010":183,"000":30,"110":15},
        {"001":183,"000":30,"011":15},
    ]
    expected_passes={"R1":213,"R2":213,"R3":213}
    checked_witnesses=0
    total_candidates=total_autos=total_images=0
    total_passes={k:0 for k in relators}
    per=[]

    for k,part in enumerate(s583d["per_sign_pattern"]):
        signs=tuple(part["signs"])
        assert part["membership_mask_histogram"]==expected_masks[k]
        assert sum(part["membership_mask_histogram"].values())==228
        original=s582["per_sign_pattern"][k]["survivor_generator_conjugators"]
        index_by_candidate={tuple(tuple(w) for w in ws):i for i,ws in enumerate(original)}
        auto_indices=set(s583a["per_sign_pattern"][k]["automorphism_candidate_indices"])
        survivors=[]
        for ws in s583["per_sign_pattern"][k]["survivor_generator_conjugators"]:
            key=tuple(tuple(w) for w in ws)
            assert key in index_by_candidate
            survivors.append(index_by_candidate[key])
        assert len(survivors)==228
        auto_count=sum(i in auto_indices for i in survivors)
        assert auto_count==198
        counts={f"R{i}":0 for i in (1,2,3)}
        for mask,n in part["membership_mask_histogram"].items():
            for j,bit in enumerate(mask,1):
                counts[f"R{j}"]+=n*int(bit)
        for name,n in counts.items(): total_passes[name]+=n
        assert counts==part["relator_images_in_normal_closure_within_four_cells"]

        witnesses=part["first_explicit_fillings"]
        for target_index,entry in witnesses.items():
            candidate_index=entry["candidate_index_in_stage582"]
            assert candidate_index in survivors
            images=candidate_images(signs,original[candidate_index])
            target=substitute(relators[f"R{target_index}"],images)
            assert list(target)==entry["relator_image"]
            cells=entry["van_kampen_cells"]
            assert len(cells)==entry["cell_count"]<=4
            assert witness_word(cells,relators)==target
            checked_witnesses+=1

        total_candidates+=len(survivors)
        total_autos+=auto_count
        total_images+=3*len(survivors)
        per.append({"signs":list(signs),"candidates":len(survivors),
                    "automorphisms_of_F3":auto_count,
                    "mask_histogram":part["membership_mask_histogram"],
                    "witnesses_recomputed":len(witnesses)})

    assert total_candidates==684 and total_autos==594 and total_images==2052
    assert total_passes==expected_passes
    assert checked_witnesses==6
    assert s583d["search"]["oriented_conjugate_cells"]==222
    assert s583d["search"]["distinct_reduced_words_in_zero_to_two_cell_dictionary"]==49279
    assert s583d["search"]["maximum_van_kampen_cells"]==4
    assert s583d["search"]["meet_in_middle_dictionary_probes"]==2052*49279
    assert s583d["summary"]["candidates_with_all_three_relators_in_bounded_normal_closure"]==0
    assert s583d["summary"]["full_normal_closure_membership_decided"] is False

    payload={
      "stage":"583-E",
      "status":"independent_stage583d_certificate_and_witness_audit_passed",
      "input_stage583d_run":49644483622,
      "summary":{
        "S4_survivors_reconciled":total_candidates,
        "automorphisms_of_F3_reconciled":total_autos,
        "relator_images_reconciled":total_images,
        "per_relator_bounded_memberships_reconciled":total_passes,
        "candidates_passing_all_three":0,
        "explicit_van_kampen_witnesses_independently_recomputed":checked_witnesses,
        "four_cell_dictionary_probes_reconciled":2052*49279
      },
      "per_sign_pattern":per,
      "limitations":[
        "This is an independent audit of Stage 583-D's certificate, partition, and six stored positive witnesses; it does not repeat the 101,120,508 dictionary probes.",
        "The underlying search remains limited to cell conjugators of reduced length at most two and products of at most four cells.",
        "No conclusion about non-membership in the full normal closure, arbitrary group automorphisms, peripheral transport, or geometric homeomorphisms is established."
      ]
    }
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))

if __name__=="__main__": main()

# Trigger the independent certificate audit workflow on main.
