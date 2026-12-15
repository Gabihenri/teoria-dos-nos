#!/usr/bin/env python3
"""Stage 406: bounded elementary Nielsen test for the marked Magnus ideal."""
import importlib.util, itertools, json
from pathlib import Path
from sympy import Matrix

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"scripts/borromean_stage404_magnus_ideal_degree4.py"
OUT=ROOT/"certificados/borromean_stage406_bounded_nielsen_test.json"
spec=importlib.util.spec_from_file_location("stage404",SOURCE)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def apply_auto(word, images):
    out=[]
    for letter in word:
        image=images[abs(letter)]
        out.extend(image if letter>0 else m.inverse_word(image))
    return m.reduce_word(out)

def lattice(words):
    rows=[row for w in words for row in m.ideal_generators(w)]
    return m.canonical_lattice(rows)

def same_rational_space(A,B):
    return A.rank()==B.rank() and A.row_join(B).rank()==A.rank()

def main():
    t=json.loads(m.T.read_text())
    b=json.loads(m.BRAID.read_text())
    psi={1:(1,),2:(-2,1),3:(-3,)}
    raw={i:m.parse_rows(b["borromean_filling"]["closure_relators"][f"r{i}"],
                        {"x1":1,"x2":2,"x3":3}) for i in (1,2,3)}
    candidate=[m.substitute(raw[i],psi) for i in (1,2,3)]
    rels=t["source_presentation"]["distinct_relators_after_tietze"]
    semi=[m.parse_rows(r,{"g68":2,"g665":1,"g668":3}) for r in rels]
    target=lattice(semi)
    baseline=lattice(candidate)

    tests=[]
    # Signed permutations: all 3! permutations and independent sign choices.
    for perm in itertools.permutations((1,2,3)):
        for signs in itertools.product((-1,1),repeat=3):
            images={i:((perm[i-1] if signs[i-1]>0 else -perm[i-1]),) for i in (1,2,3)}
            tests.append(("signed_permutation",images))
    # Elementary Nielsen transvections x_i -> x_i x_j^{eps}.
    for i in (1,2,3):
        for j in (1,2,3):
            if i==j: continue
            for eps in (-1,1):
                images={k:(k,) for k in (1,2,3)}
                images[i]=(i,eps*j)
                tests.append(("right_transvection",images))

    matches=[]
    integral_matches=[]
    rank_mismatches=[]
    for kind,images in tests:
        transformed=[apply_auto(w,images) for w in candidate]
        H=lattice(transformed)
        if same_rational_space(H,target):
            matches.append({"kind":kind,"images":{str(k):list(v) for k,v in images.items()}})
            if H==target:
                integral_matches.append({"kind":kind,"images":{str(k):list(v) for k,v in images.items()}})
        if H.rank()!=target.rank():
            rank_mismatches.append({"kind":kind,"images":{str(k):list(v) for k,v in images.items()},"rank":H.rank()})

    payload={
      "stage":406,
      "question":"Does a single signed permutation or elementary right Nielsen transvection carry the candidate truncated Magnus ideal to the semisimplicial ideal, over Q and over Z?",
      "tested_transformations":len(tests),
      "signed_permutations":48,
      "elementary_right_transvections":12,
      "target_rational_rank":target.rank(),
      "candidate_rational_rank_before_transform":baseline.rank(),
      "rational_spaces_equal_before_transform":same_rational_space(baseline,target),
      "matches":matches,
      "matches_found":len(matches),
      "integral_lattice_matches":integral_matches,
      "integral_lattice_matches_found":len(integral_matches),
      "rank_mismatches":rank_mismatches,
      "conclusion":("A tested elementary Nielsen transformation aligns the rational ideal spaces; the integral-lattice comparison is recorded separately." if matches else "No transformation in this finite one-step family aligns the rational ideal spaces. This is only a bounded negative result, not an obstruction to arbitrary Aut(F3), especially IA automorphisms or compositions."),
      "limitations":[
        "Only 48 signed permutations and 12 single right transvections are tested.",
        "No compositions of Nielsen moves are tested.",
        "Automorphisms acting trivially on abelianization (IA automorphisms) are not exhaustively treated.",
        "Equality of truncated Magnus ideal spaces is not identified with isomorphism of the original groups or their class-four nilpotent quotients."
      ]
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(json.dumps(payload,indent=2))
if __name__=="__main__": main()
