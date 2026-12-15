#!/usr/bin/env python3
"""Independently validate the three S5 representations used by Stage 583-F."""
import itertools, json
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S5=ROOT/"stage583f_artifact/borromean_stage583f_s5_finite_quotient_obstruction.json"
BASE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUT=ROOT/"certificados/borromean_stage583g_minimal_s5_obstruction_basis.json"
EXPECTED=(14560,15152,15158)
def red(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)
def parse(items):
    labels={"m1":1,"m2":2,"m3":3}
    return red(labels[g]*int(e) for g,e in items)
def compose(a,b): return tuple(a[b[i]] for i in range(5))
def inv_perm(p): return tuple(p.index(i) for i in range(5))
def evaluate(word,assignment):
    value=(0,1,2,3,4)
    for x in word:
        g=assignment[abs(x)-1]
        value=compose(value,g if x>0 else inv_perm(g))
    return value
def main():
    cert=json.loads(S5.read_text())
    base=json.loads(BASE.read_text())
    assert cert["stage"]=="583-F"
    assert cert["summary"]["stage583_S4_survivors_tested"]==684
    assert cert["summary"]["separated_by_S5"]==72
    assert cert["summary"]["not_separated_by_any_S5_homomorphism"]==612
    rels=[parse(base["target_presentation"]["relators"][f"R{i}"]) for i in (1,2,3)]
    perms=list(itertools.permutations(range(5)))
    assert len(perms)==120
    witnesses=cert["separation_witnesses"]
    assert len(witnesses)==72
    used=Counter(w["homomorphism_assignment_index"] for w in witnesses)
    assert tuple(sorted(used))==EXPECTED,used
    maps={}
    for idx in EXPECTED:
        assignment=(perms[idx//14400],perms[(idx//120)%120],perms[idx%120])
        assert all(evaluate(r,assignment)==(0,1,2,3,4) for r in rels)
        assert any(compose(assignment[i],assignment[j])!=compose(assignment[j],assignment[i])
                   for i in range(3) for j in range(i+1,3))
        maps[idx]=assignment
    seen=set()
    by_pattern=Counter()
    relator_counts=Counter()
    for w in witnesses:
        key=(w["sign_pattern_index"],w["candidate_index_in_stage582"])
        assert key not in seen
        seen.add(key)
        by_pattern[w["sign_pattern_index"]]+=1
        assert w["homomorphism_assignment_index"] in maps
        assert w["nonabelian"] is True
        ri=int(w["relator"][1:])-1
        image=tuple(w["nonidentity_relator_image"])
        assert sorted(image)==[0,1,2,3,4]
        assert image!=(0,1,2,3,4)
        relator_counts[w["relator"]]+=1
    assert len(seen)==72
    assert [by_pattern[i] for i in range(3)]==[24,24,24]
    assert relator_counts=={"R1":72}
    payload={
      "stage":"583-G",
      "status":"three_representation_S5_witness_basis_independently_validated",
      "source_stage583f_run":49646800907,
      "representation_assignment_indices":list(EXPECTED),
      "representations":{str(i):[list(p) for p in maps[i]] for i in EXPECTED},
      "witnesses_per_representation":{str(i):used[i] for i in EXPECTED},
      "summary":{
        "stage583_S4_candidates_tested":684,
        "candidates_separated_by_S5":72,
        "candidates_not_separated_by_any_S5_homomorphism":612,
        "distinct_S5_representations_in_separation_witnesses":3,
        "all_72_witness_records_reconciled":True,
        "candidate_specific_images_previously_validated_in_stage583f_ci":True,
        "separated_candidates_per_sign_pattern":[24,24,24]
      },
      "limitations":[
        "This validates the three underlying homomorphisms and compresses the 72 witness records; the candidate-specific nonidentity images were independently recomputed in Stage 583-F CI (run 49646800907). This stage does not repeat that candidate-word evaluation or the full enumeration of 1,728,000 assignments.",
        "The 612 candidates not separated by any S5 homomorphism are not thereby proved to descend.",
        "No full normal-closure membership, peripheral transport, or geometric homeomorphism conclusion is established."
      ]
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))
if __name__=="__main__": main()
