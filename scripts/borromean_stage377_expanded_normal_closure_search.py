#!/usr/bin/env python3
"""Stage 377: exhaustive bounded normal-closure search via meet in the middle.

Tests whether each relator on either side is a product of at most three
conjugates of relators (or inverses) from the other side. Each conjugator is
a freely reduced word of length at most two in m1,m2,m3. Equality is exact
in the free group; cyclic rotations of the target are allowed.
This is a finite search, not a decision procedure for normal-closure equality.
"""
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
B=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
PREV=ROOT/"certificados/borromean_stage376_bounded_normal_closure_search.json"
CERT=ROOT/"certificados/borromean_stage377_expanded_normal_closure_search.json"

def red(w):
    out=[]
    for a in w:
        if out and out[-1][0]==a[0] and out[-1][1]==-a[1]: out.pop()
        else: out.append(a)
    return tuple(out)
def inv(w): return tuple((g,-e) for g,e in reversed(w))
def mul(*ws):
    z=()
    for w in ws: z=red(z+tuple(w))
    return z
def conj(c,w): return mul(c,w,inv(c))
def rotations(w):
    w=red(w)
    if not w: return {w}
    return {w[i:]+w[:i] for i in range(len(w))}
def letters(names): return [(n,e) for n in names for e in (1,-1)]
def conjugators(names,max_len=2):
    L=letters(names); out=[()]
    for n in range(1,max_len+1):
        for word in itertools.product(L, repeat=n):
            if all(word[i][0]!=word[i+1][0] or word[i][1]!=-word[i+1][1] for i in range(n-1)):
                out.append(word)
    return out
def family(relators,names):
    out={}
    for key,r in relators.items():
        for sign,q in ((1,r),(-1,inv(r))):
            for c in conjugators(names):
                word=conj(c,q)
                out.setdefault(word,{"relator":key,"sign":sign,
                                     "conjugator":[list(x) for x in c]})
    return out
def search(targets,source_relators,names):
    atoms=family(source_relators,names)
    identity=()
    # All products of at most two elementary conjugates.
    pairs={identity:[]}
    for a,wa in atoms.items():
        pairs.setdefault(a,[wa])
    for a,wa in atoms.items():
        for b,wb in atoms.items():
            pairs.setdefault(mul(a,b),[wa,wb])
    # For each target, split target = (one/two factors) * (zero/one factor).
    hits={}
    for name,target in targets.items():
        witness=None
        for cyc in rotations(target):
            for suffix,meta in [(identity,None),*atoms.items()]:
                needed=mul(cyc,inv(suffix))
                if needed in pairs:
                    factors=pairs[needed]+([] if meta is None else [meta])
                    witness={"factors":factors,
                             "product":[list(x) for x in mul(needed,suffix)],
                             "cyclic_rotation_of_target":True}
                    break
            if witness: break
        hits[name]=witness
    return {"atom_count":len(atoms),"pair_product_count":len(pairs),
            "raw_ordered_two_factor_combinations":len(atoms)**2,
            "conjugator_word_count":len(conjugators(names)),
            "max_conjugator_length":2,"max_conjugate_factors":3,
            "targets":{k:len(v) for k,v in targets.items()},
            "hits":hits,"all_targets_found":all(v is not None for v in hits.values())}
def main():
    w=json.loads(W.read_text()); b=json.loads(B.read_text()); prev=json.loads(PREV.read_text()); cert=json.loads(CERT.read_text())
    wr={k:tuple((g,int(e)) for g,e in v) for k,v in w["target_presentation"]["relators"].items()}
    br={k:tuple((g.replace("x","m"),int(e)) for g,e in v)
        for k,v in b["borromean_filling"]["closure_relators"].items()}
    forward=search(br,wr,["m1","m2","m3"])
    reverse=search(wr,br,["m1","m2","m3"])
    assert forward["atom_count"]==222 and reverse["atom_count"]==222
    assert forward["conjugator_word_count"]==37
    assert reverse["conjugator_word_count"]==37
    assert prev["stage"]==376
    assert not forward["all_targets_found"]
    assert reverse["hits"]["R1"] is None and reverse["hits"]["R2"] is None
    assert reverse["hits"]["R3"] is not None
    # Validate the independently stored certificate by exact free reduction.
    witness=cert["wirtinger_relators_in_candidate_normal_closure"]["R3"]
    product=()
    for factor in witness["factors"]:
        base=br[factor["relator"]]
        if factor["sign"]==-1: base=inv(base)
        conjugator=tuple((g,int(e)) for g,e in factor["conjugator"])
        product=mul(product,conj(conjugator,base))
    assert product in rotations(wr["R3"])
    assert cert["logical_conclusion"]["equality_of_normal_closures_proved"] is False
    result={"stage":377,
      "method":"meet-in-the-middle exact free-group search",
      "candidate_relators_in_wirtinger_normal_closure":forward,
      "wirtinger_relators_in_candidate_normal_closure":reverse,
      "mutual_inclusion_within_search_bound":forward["all_targets_found"] and reverse["all_targets_found"],
      "comparison_to_stage376":"expands from <=2 factors/conjugator length <=1 to <=3 factors/conjugator length <=2",
      "logical_limit":"Failure to find a witness within these bounds proves neither non-membership nor inequality of normal closures.",
      "normal_closure_equality_proved":forward["all_targets_found"] and reverse["all_targets_found"]}
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__": main()
