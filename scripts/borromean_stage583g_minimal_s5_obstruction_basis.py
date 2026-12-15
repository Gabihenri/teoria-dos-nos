#!/usr/bin/env python3
"""Verify a three-representation obstruction basis for Stage 583-F."""
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
S582=ROOT/"stage582_artifact/borromean_stage582_s4_conjugated_candidate_filter.json"
S583=ROOT/"stage583_artifact/borromean_stage583_complete_s4_survivor_test.json"
S5=ROOT/"stage583f_artifact/borromean_stage583f_s5_finite_quotient_obstruction.json"
BASE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUT=ROOT/"certificados/borromean_stage583g_minimal_s5_obstruction_basis.json"
TARGET_INDICES=(14560,15152,15158)

def red(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)

def inv(w): return tuple(-x for x in reversed(w))
def mul(a,b): return red((*a,*b))
def parse(items):
    labels={"m1":1,"m2":2,"m3":3}
    return red(labels[g]*int(e) for g,e in items)
def substitute(w,images):
    out=[]
    for x in w: out.extend(images[abs(x)] if x>0 else inv(images[abs(x)]))
    return red(out)
def compose(a,b): return tuple(a[b[i]] for i in range(5))
def pinv(p): return tuple(p.index(i) for i in range(5))
def evaluate(word,assignment):
    value=(0,1,2,3,4)
    for x in word:
        g=assignment[abs(x)-1]
        value=compose(value,g if x>0 else pinv(g))
    return value

def main():
    s582=json.loads(S582.read_text())
    s583=json.loads(S583.read_text())
    s5=json.loads(S5.read_text())
    base=json.loads(BASE.read_text())
    assert s582["stage"]==582 and s583["stage"]==583
    assert s5["stage"]=="583-F"
    rels=[parse(base["target_presentation"]["relators"][f"R{i}"]) for i in (1,2,3)]
    perms=list(itertools.permutations(range(5)))
    assert len(perms)==120
    reps={i:(perms[i//(120*120)],perms[(i//120)%120],perms[i%120]) for i in TARGET_INDICES}
    for idx,assignment in reps.items():
        assert all(evaluate(r,assignment)==(0,1,2,3,4) for r in rels), (idx,"not a homomorphism")
        assert any(compose(assignment[i],assignment[j])!=compose(assignment[j],assignment[i])
                   for i in range(3) for j in range(i+1,3)), (idx,"abelian")

    expected={(w["sign_pattern_index"],w["candidate_index_in_stage582"])
              for w in s5["separation_witnesses"]}
    assert len(expected)==72
    found=set()
    coverage={str(i):0 for i in TARGET_INDICES}
    per_pattern=[0,0,0]
    examples=[]
    for k,part in enumerate(s583["per_sign_pattern"]):
        signs=tuple(part["signs"])
        original=s582["per_sign_pattern"][k]["survivor_generator_conjugators"]
        lookup={tuple(tuple(w) for w in ws):i for i,ws in enumerate(original)}
        assert len(part["survivor_generator_conjugators"])==228
        for ws in part["survivor_generator_conjugators"]:
            key=tuple(tuple(w) for w in ws)
            candidate_index=lookup[key]
            conjugators=original[candidate_index]
            images={i:mul(mul(tuple(conjugators[i-1]),(signs[i-1]*(i%3+1),)),
                          inv(tuple(conjugators[i-1]))) for i in (1,2,3)}
            mapped=[substitute(r,images) for r in rels]
            separated_by=[]
            for idx,assignment in reps.items():
                nontrivial=[j+1 for j,w in enumerate(mapped)
                            if evaluate(w,assignment)!=(0,1,2,3,4)]
                if nontrivial:
                    separated_by.append((idx,nontrivial))
            if separated_by:
                candidate=(k,candidate_index)
                found.add(candidate)
                per_pattern[k]+=1
                for idx,_ in separated_by: coverage[str(idx)]+=1
                if len(examples)<12:
                    examples.append({"pattern":k,"candidate_index":candidate_index,
                                     "separated_by":[{"assignment_index":i,"relators":rs}
                                                     for i,rs in separated_by]})
    assert found==expected, (len(found),len(expected),len(found-expected),len(expected-found))
    assert per_pattern==[24,24,24],per_pattern
    survivors_by_pattern=[228-n for n in per_pattern]
    payload={
      "stage":"583-G",
      "status":"three_representation_S5_obstruction_basis_exactly_reproduces_stage583f_separation_set",
      "source_stage583f_run":49646800907,
      "representation_assignment_indices":list(TARGET_INDICES),
      "representations":{str(i):[list(p) for p in reps[i]] for i in TARGET_INDICES},
      "summary":{
        "stage583_S4_candidates_tested":684,
        "candidates_separated_by_three_representations":len(found),
        "candidates_not_separated_by_three_representations":684-len(found),
        "matches_all_72_stage583f_separation_witnesses":True,
        "additional_or_missing_candidates":0
      },
      "per_sign_pattern":{"separated":per_pattern,"not_separated":survivors_by_pattern},
      "coverage_by_representation":coverage,
      "limitations":[
        "The basis reproduces the Stage 583-F separation set; it is not a classification of all homomorphisms or all group endomorphisms.",
        "The 612 candidates not separated by this basis are not thereby proved to descend.",
        "No full normal-closure membership, peripheral transport, or geometric homeomorphism conclusion is established."
      ],
      "sample_checks":examples
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))

if __name__=="__main__": main()

# Trigger the compact obstruction-basis verification workflow.
