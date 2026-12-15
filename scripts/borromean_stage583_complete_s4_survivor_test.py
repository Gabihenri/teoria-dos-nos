#!/usr/bin/env python3
"""Stage 583: exhaust all S4 representations on the Stage 582 survivors.

Each candidate is tested against every homomorphism G -> S4 found by exhaustive
enumeration. A candidate is removed at its first representation/relator
failure. Passing all S4 homomorphisms is still only a necessary condition for
descent to G.
"""
import itertools, json, time, os
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CERT=ROOT/"certificados"
OUT=CERT/"borromean_stage583_complete_s4_survivor_test.json"
SIGNS=((1,-1,-1),(-1,1,-1),(-1,-1,1))
ID=(0,1,2,3)
PERMS=list(itertools.permutations(range(4)))
ALPHABET=(1,-1,2,-2,3,-3)

def compose(a,b):
    return tuple(a[b[i]] for i in range(4))
def invp(p):
    return tuple(p.index(i) for i in range(4))
def eval_word(word,images,inverse_images=None):
    if inverse_images is None:
        inverse_images={i:invp(images[i]) for i in images}
    value=ID
    for letter in word:
        g=images[abs(letter)] if letter>0 else inverse_images[abs(letter)]
        value=compose(value,g)
    return value
def is_nonabelian(assignment):
    return any(compose(assignment[i],assignment[j]) !=
               compose(assignment[j],assignment[i])
               for i in range(3) for j in range(i+1,3))
def parse(items):
    return tuple((1 if e>0 else -1)*int(g[1:]) for g,e in items)
def red(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)
def words_ball(radius):
    out=[()]
    for n in range(1,radius+1):
        for w in itertools.product(ALPHABET,repeat=n):
            if all(w[i]!=-w[i+1] for i in range(n-1)):
                out.append(w)
    return out
def conjugate(c,w):
    return red(tuple(c)+tuple(w)+tuple(-x for x in reversed(c)))

def main():
    base=json.loads((CERT/"borromean_stage329_explicit_wirtinger_isomorphism.json").read_text())
    stage581=json.loads((CERT/"borromean_stage581_s4_finite_quotient_obstruction.json").read_text())
    archived_paths=list((ROOT/"stage582_artifact").rglob("borromean_stage582_s4_conjugated_candidate_filter.json"))
    assert len(archived_paths)==1, f"Expected exactly one archived Stage 582 full output, found {len(archived_paths)}"
    stage582_full=json.loads(archived_paths[0].read_text())
    rels=[parse(base["target_presentation"]["relators"][f"R{i}"]) for i in (1,2,3)]
    conjugators=words_ball(2)
    assert len(conjugators)==37

    # Enumerate all homomorphisms G -> S4 exactly.
    valid=[]
    for assignment_tuple in itertools.product(PERMS,repeat=3):
        assignment={i+1:assignment_tuple[i] for i in range(3)}
        if all(eval_word(r,assignment)==ID for r in rels):
            valid.append(assignment_tuple)
    assert len(valid)==3168
    # Put nonabelian representations first: abelian representations cannot
    # distinguish these exponent-zero relators and would only waste work.
    valid.sort(key=lambda a: (not is_nonabelian(a), a))

    # For each valid representation, precompute all possible conjugated
    # generator images. This keeps the candidate loop to table lookups.
    caches=[]
    for assignment_tuple in valid:
        assignment={i+1:assignment_tuple[i] for i in range(3)}
        table={}
        for i in (1,2,3):
            j=i%3+1
            for eps in (-1,1):
                for w in conjugators:
                    cw=eval_word(w,assignment)
                    middle=assignment[j] if eps==1 else invp(assignment[j])
                    table[(i,eps,w)]=compose(compose(cw,middle),invp(cw))
        caches.append(table)

    per_sign=[]
    total_initial=0
    total_representation_tests=0
    total_rejected=0
    total_survivors=0
    started=time.monotonic()
    selected_indices = [int(os.environ["STAGE583_SIGN_INDEX"])] if "STAGE583_SIGN_INDEX" in os.environ else list(range(3))
    assert all(0 <= i < 3 for i in selected_indices)
    for k in selected_indices:
        signs=SIGNS[k]
        print(f"Starting sign pattern {k+1}/3: {signs}; candidates={stage581_count(stage581,k)}", flush=True)
        witness=stage581["results"][k]["tests"][0]["witness"]
        witness_tuple=tuple(tuple(p) for p in witness["meridian_images"])
        witness_index=valid.index(witness_tuple)
        # Reconstruct exactly the Stage 582 survivors under the selected rep.
        initial=[]
        witness_cache=caches[witness_index]
        for ws in itertools.product(conjugators,repeat=3):
            images={i:witness_cache[(i,signs[i-1],ws[i-1])] for i in (1,2,3)}
            if all(eval_word(r,images)==ID for r in rels):
                initial.append(ws)
        assert len(initial)==stage581_count(stage581,k)
        reproduced=[[list(w) for w in ws] for ws in initial]
        archived=stage582_full["per_sign_pattern"][k]["survivor_generator_conjugators"]
        assert reproduced==archived, f"Stage 582 survivor list mismatch for sign pattern {k}"
        total_initial+=len(initial)

        survivors=[]
        fail_hist={}
        first_fail=None
        rep_tests=0
        for candidate_index,ws in enumerate(initial,1):
            if candidate_index==1 or candidate_index%100==0 or candidate_index==len(initial):
                elapsed=time.monotonic()-started
                print(f"Stage 583 progress: sign={k+1}/3 candidate={candidate_index}/{len(initial)} total_candidates={total_initial+candidate_index-len(initial)} elapsed_seconds={elapsed:.1f}", flush=True)
            separated=False
            for ri,(assignment_tuple,table) in enumerate(zip(valid,caches)):
                if ri==witness_index:
                    continue
                rep_tests+=1
                images={i:table[(i,signs[i-1],ws[i-1])] for i in (1,2,3)}
                inverse_images={i:invp(images[i]) for i in (1,2,3)}
                failed_index=None
                failed_value=None
                for j,r in enumerate(rels):
                    value=eval_word(r,images,inverse_images)
                    if value!=ID:
                        failed_index=j
                        failed_value=value
                        break
                if failed_index is not None:
                    separated=True
                    fail_hist[str(ri)]=fail_hist.get(str(ri),0)+1
                    if first_fail is None:
                        first_fail={
                          "generator_conjugators":[list(w) for w in ws],
                          "representation_meridian_images":[list(p) for p in assignment_tuple],
                          "nontrivial_relator_images":[
                            {"relator":f"R{failed_index+1}","permutation":list(failed_value)}
                          ]
                        }
                    break
            if not separated:
                survivors.append([list(w) for w in ws])
        total_representation_tests+=rep_tests
        total_rejected+=len(initial)-len(survivors)
        total_survivors+=len(survivors)
        per_sign.append({
          "signs":list(signs),
          "initial_stage582_survivors":len(initial),
          "tested_against_all_other_s4_representations":rep_tests,
          "separated_by_an_additional_s4_representation":len(initial)-len(survivors),
          "survive_all_3168_s4_representations":len(survivors),
          "first_additional_obstruction":first_fail,
          "survivor_generator_conjugators":survivors
        })

    is_shard = "STAGE583_SIGN_INDEX" in os.environ
    payload={
      "stage":583,
      "status":"partial_sign_pattern_test" if is_shard else "complete_S4_family_test_completed_for_stage582_survivors",
      "shard_sign_index":int(os.environ["STAGE583_SIGN_INDEX"]) if is_shard else None,
      "inputs":[
        "certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
        "certificados/borromean_stage581_s4_finite_quotient_obstruction.json",
        "certificados/borromean_stage582_s4_conjugated_candidate_filter.json"
      ],
      "search":{
        "finite_group":"S4",
        "all_assignments_examined":len(PERMS)**3,
        "valid_homomorphisms_G_to_S4":len(valid),
        "generator_conjugator_radius":2,
        "reduced_conjugators_per_generator":len(conjugators),
        "initial_candidates_from_stage582":total_initial,
        "stage582_survivor_lists_match_archived_full_output":True,
        "additional_representations_available_per_candidate":len(valid)-1,
          "total_s4_representations_covered_including_stage582_witness":len(valid),
        "selected_stage582_witness_skipped_after_initial_filter":True
      },
      "summary":{
        "stage582_survivors_retested":total_initial,
        "additional_s4_representations_available_per_candidate":len(valid)-1,
        "additional_representation_tests_performed":total_representation_tests,
        "candidates_separated_by_additional_S4_representations":total_rejected,
        "candidates_surviving_every_homomorphism_to_S4":total_survivors,
        "survival_proves_descent_to_presented_group":False,
        "automorphism_or_homeomorphism_classified":False
      },
      "per_sign_pattern":per_sign,
      "limitations":[
        "Only candidates in the Stage 582 conjugator-radius-two family are considered.",
        "Passing every homomorphism to S4 does not prove membership in the normal closure or descent to the presented group.",
        "No inverse maps, free-group automorphism certificates, peripheral transport, or geometric realization are established.",
        "The S4 representation family is exhaustive, but larger finite quotients and non-finite methods remain untested."
      ],
      "next":"For any candidates surviving all S4 representations, test larger finite quotients and exact van Kampen/Nielsen criteria; if none survive, enlarge the conjugator radius or change the candidate family."
    }
    out_path = CERT/f"borromean_stage583_sign_{selected_indices[0]}.json" if is_shard else OUT
    out_path.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))

def stage581_count(stage581,k):
    # Stage 582 certificate counts are deterministic; keep this assertion
    # independent of the large survivor-list artifact.
    return (6406,6348,6406)[k]

if __name__=="__main__": main()
