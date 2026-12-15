#!/usr/bin/env python3
"""Prepare all 684 Stage 583 S4 survivors for the exhaustive S5 test."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
S582=ROOT/"stage582_artifact/borromean_stage582_s4_conjugated_candidate_filter.json"
S583=ROOT/"stage583_artifact/borromean_stage583_complete_s4_survivor_test.json"
BASE=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUT=ROOT/"stage583f_candidates.txt"

def red(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)

def inv(word): return tuple(-x for x in reversed(word))
def mul(a,b): return red((*a,*b))

def parse(items):
    labels={"m1":1,"m2":2,"m3":3}
    return red(labels[g]*int(e) for g,e in items)

def substitute(word,images):
    out=[]
    for x in word:
        out.extend(images[abs(x)] if x>0 else inv(images[abs(x)]))
    return red(out)

def main():
    s582=json.loads(S582.read_text())
    s583=json.loads(S583.read_text())
    base=json.loads(BASE.read_text())
    assert s582["stage"]==582 and s583["stage"]==583
    relators=[parse(base["target_presentation"]["relators"][f"R{i}"]) for i in (1,2,3)]
    total=0
    with OUT.open("w") as f:
        f.write(str(sum(len(p["survivor_generator_conjugators"]) for p in s583["per_sign_pattern"]))+"\n")
        for k,part in enumerate(s583["per_sign_pattern"]):
            signs=tuple(part["signs"])
            original=s582["per_sign_pattern"][k]["survivor_generator_conjugators"]
            index_by_candidate={tuple(tuple(w) for w in ws):i for i,ws in enumerate(original)}
            assert len(part["survivor_generator_conjugators"])==228
            for ws in part["survivor_generator_conjugators"]:
                key=tuple(tuple(w) for w in ws)
                assert key in index_by_candidate
                candidate_index=index_by_candidate[key]
                conjugators=original[candidate_index]
                images={i:mul(mul(tuple(conjugators[i-1]),
                                  (signs[i-1]*(i%3+1),)),
                              inv(tuple(conjugators[i-1]))) for i in (1,2,3)}
                mapped=[substitute(r,images) for r in relators]
                f.write(f"{k} {candidate_index} ")
                for word in mapped:
                    f.write(str(len(word))+" "+" ".join(map(str,word))+" ")
                f.write("\n")
                total+=1
    assert total==684
    print(f"Prepared {total} candidates; three relator images per candidate.")

if __name__=="__main__": main()

# Trigger the Stage 583-F finite-quotient workflow on main.
