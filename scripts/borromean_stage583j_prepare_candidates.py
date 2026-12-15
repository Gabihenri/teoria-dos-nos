#!/usr/bin/env python3
"""Prepare the 612 Stage 583-F survivors and 5,698 S6 orbit representatives."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S582=ROOT/"stage582_artifact/borromean_stage582_s4_conjugated_candidate_filter.json"
S5=ROOT/"stage583f_artifact/borromean_stage583f_s5_finite_quotient_obstruction.json"
SI=ROOT/"stage583i_artifact/borromean_stage583i_s6_conjugacy_orbits.json"
BASE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUT=ROOT/"stage583j_inputs.txt"
def red(w):
    out=[]
    for x in w:
        if out and out[-1]==-x:out.pop()
        else:out.append(x)
    return tuple(out)
def inv(w):return tuple(-x for x in reversed(w))
def mul(a,b):return red((*a,*b))
def parse(items):
    labels={"m1":1,"m2":2,"m3":3}
    return red(labels[g]*int(e) for g,e in items)
def sub(w,images):
    out=[]
    for x in w:out.extend(images[abs(x)] if x>0 else inv(images[abs(x)]))
    return red(out)
def main():
    s582=json.loads(S582.read_text())
    s5=json.loads(S5.read_text())
    si=json.loads(SI.read_text())
    base=json.loads(BASE.read_text())
    assert s582["stage"]==582 and s5["stage"]=="583-F" and si["stage"]=="583-I"
    reps=si["representatives"]
    assert len(reps)==5698
    rels=[parse(base["target_presentation"]["relators"][f"R{i}"]) for i in (1,2,3)]
    candidates=[]
    for k,part in enumerate(s5["per_sign_pattern"]):
        signs=tuple(part["signs"])
        original=s582["per_sign_pattern"][k]["survivor_generator_conjugators"]
        ids=part["survivor_candidate_indices_in_stage582"]
        assert len(ids)==204
        for candidate_index in ids:
            conjugators=original[candidate_index]
            images={i:mul(mul(tuple(conjugators[i-1]),
                              (signs[i-1]*(i%3+1),)),
                          inv(tuple(conjugators[i-1]))) for i in (1,2,3)}
            mapped=[sub(r,images) for r in rels]
            candidates.append((k,candidate_index,mapped))
    assert len(candidates)==612
    with OUT.open("w") as f:
        f.write(str(len(reps))+"\n")
        for a,b,c in reps:f.write(f"{a} {b} {c}\n")
        f.write(str(len(candidates))+"\n")
        for k,idx,words in candidates:
            f.write(f"{k} {idx}\n")
            for w in words:f.write(str(len(w))+" "+" ".join(map(str,w))+"\n")
    print(f"Prepared {len(reps)} S6 orbit representatives and {len(candidates)} candidate maps.")
if __name__=="__main__":main()
