#!/usr/bin/env python3
"""Stage 581: finite S4 quotient obstruction for pure signed cyclic maps.

Enumerate every assignment of the three Wirtinger meridians to S4, retain
exactly the assignments satisfying R1,R2,R3, then test whether each pure
signed cyclic map (and its explicit inverse) preserves the relators in every
such representation. A single nonidentity relator image is a rigorous
obstruction to descending to the presented group.
"""
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CERT=ROOT/"certificados"
OUT=CERT/"borromean_stage581_s4_finite_quotient_obstruction.json"
SIGNS=((1,-1,-1),(-1,1,-1),(-1,-1,1))
ID=(0,1,2,3)
PERMS=list(itertools.permutations(range(4)))

def compose(a,b):
    """Function composition a after b; tuples store images of 0,1,2,3."""
    return tuple(a[b[i]] for i in range(4))
def inverse(p):
    return tuple(p.index(i) for i in range(4))
def evaluate(word,assignment):
    value=ID
    for letter in word:
        g=assignment[abs(letter)-1]
        if letter<0: g=inverse(g)
        value=compose(value,g)
    return value
def parse(items):
    idx={"m1":1,"m2":2,"m3":3}
    return tuple((1 if e>0 else -1)*idx[g] for g,e in items)
def reduce_word(word):
    out=[]
    for a in word:
        if out and out[-1]==-a: out.pop()
        else: out.append(a)
    return tuple(out)
def substitute(word,images):
    out=[]
    for letter in word:
        w=images[abs(letter)]
        out.extend(w if letter>0 else tuple(-a for a in reversed(w)))
    return reduce_word(out)
def pure_images(signs):
    return {i:((i%3+1)*signs[i-1],) for i in (1,2,3)}
def inverse_pure_images(signs):
    out={}
    for i in (1,2,3):
        out[i%3+1]=(i*signs[i-1],)
    return out
def is_nonabelian(assignment):
    return any(compose(assignment[i],assignment[j]) !=
               compose(assignment[j],assignment[i])
               for i in range(3) for j in range(i+1,3))

def main():
    data=json.loads((CERT/"borromean_stage329_explicit_wirtinger_isomorphism.json").read_text())
    rels={f"R{i}":parse(data["target_presentation"]["relators"][f"R{i}"])
          for i in (1,2,3)}
    valid=[]
    for assignment in itertools.product(PERMS,repeat=3):
        if all(evaluate(w,assignment)==ID for w in rels.values()):
            valid.append({"assignment":assignment,
                          "nonabelian":is_nonabelian(assignment)})
    nonabelian=[v for v in valid if v["nonabelian"]]
    results=[]
    for signs in SIGNS:
        directions=[]
        for direction,images in (("forward",pure_images(signs)),
                                 ("inverse",inverse_pure_images(signs))):
            separated=[]
            separated_nonabelian=[]
            witness=None
            for item in valid:
                assignment=item["assignment"]
                failed=[]
                for name,w in rels.items():
                    value=evaluate(substitute(w,images),assignment)
                    if value!=ID:
                        failed.append({"relator":name,"image_permutation":list(value)})
                if failed:
                    separated.append(assignment)
                    if item["nonabelian"]:
                        separated_nonabelian.append(assignment)
                    if witness is None and item["nonabelian"]:
                        witness={"meridian_images":[list(p) for p in assignment],
                                 "failed_relator_images":failed}
            directions.append({
                "direction":direction,
                "representations_separating_map":len(separated),
                "nonabelian_representations_separating_map":len(separated_nonabelian),
                "witness":witness,
                "map_descends_to_presented_group":len(separated)==0
            })
        results.append({"signs":list(signs),"tests":directions})
    payload={
      "stage":581,
      "status":"exhaustive_s4_finite_quotient_obstruction_completed",
      "input":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
      "finite_group":"S4",
      "permutation_convention":"Each tuple [p(0),p(1),p(2),p(3)] records a permutation; multiplication is function composition a after b; words are evaluated from left to right by repeated composition.",
      "search":{
        "all_permutations":len(PERMS),
        "assignments_examined":len(PERMS)**3,
        "homomorphisms_satisfying_all_three_relators":len(valid),
        "nonabelian_homomorphisms":len(nonabelian),
        "abelian_homomorphisms":len(valid)-len(nonabelian)
      },
      "criterion":"If a representation rho kills R1,R2,R3 but rho(phi(Ri)) is nonidentity for some relator, then phi(Ri) is not in the normal closure of the defining relators; hence phi does not descend to an endomorphism of the presented group.",
      "results":results,
      "summary":{
        "pure_signed_maps_tested":len(SIGNS),
        "all_three_forward_maps_separated":all(any(t["direction"]=="forward" and t["representations_separating_map"]>0 for t in r["tests"]) for r in results),
        "all_three_inverse_maps_separated":all(any(t["direction"]=="inverse" and t["representations_separating_map"]>0 for t in r["tests"]) for r in results),
        "pure_maps_descending_to_group":sum(all(t["map_descends_to_presented_group"] for t in r["tests"] if t["direction"]=="forward") for r in results),
        "automorphism_group_classified":False
      },
      "limitations":[
        "The conclusion concerns only the three pure signed cyclic maps and their explicit inverses.",
        "A finite quotient obstruction proves failure to descend for a specific map; absence of an obstruction in S4 would not prove descent.",
        "Maps with nontrivial generator conjugators are not classified.",
        "No geometric homeomorphism or isotopy is constructed."
      ],
      "next":"Use the finite-quotient obstruction to prune the pure signed representatives from future peripheral-lift searches; investigate nontrivial conjugated maps with a systematic Nielsen/Whitehead or larger finite-quotient search."
    }
    OUT.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(payload,indent=2,ensure_ascii=False))

if __name__=="__main__": main()
