#!/usr/bin/env python3
"""Stage 376: bounded normal-closure search between braid and Wirtinger relators.

This is deliberately a finite, reproducible probe, not a decision procedure.
It tests products of at most two conjugates of relators (or inverses), where
the conjugating word has length at most one. Equality is checked in the free
group, allowing cyclic rotation of the target (absorbed by conjugation).
"""
import itertools, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
B=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
CERT=ROOT/"certificados/borromean_stage376_bounded_normal_closure_search.json"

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
def conjugators(names):
    L=letters(names)
    return [()] + [(x,) for x in L]
def family(relators,names):
    out={}
    for key,r in relators.items():
        for sign,q in ((1,r),(-1,inv(r))):
            for c in conjugators(names):
                word=conj(c,q)
                out.setdefault(word,{"relator":key,"sign":sign,
                                     "conjugator":[list(x) for x in c]})
    return out
def search(targets, source_relators, source_names):
    atoms=family(source_relators,source_names)
    products={a:[w] for a,w in atoms.items()}
    for a,wa in atoms.items():
        for b,wb in atoms.items():
            products.setdefault(mul(a,b),[wa,wb])
    hits={}
    for name,target in targets.items():
        cyc=rotations(target)
        found=next(((p,ws) for p,ws in products.items() if p in cyc),None)
        hits[name]=None if found is None else {
            "product":[list(x) for x in found[0]],
            "factors":found[1],
            "cyclic_rotation_of_target":True}
    return {"atom_count":len(atoms),"ordered_two_factor_products":len(atoms)**2,
            "targets":{k:len(v) for k,v in targets.items()},
            "hits":hits,"all_targets_found":all(v is not None for v in hits.values())}

def main():
    w=json.loads(W.read_text())
    b=json.loads(B.read_text())
    wr={k:tuple((g,int(e)) for g,e in v) for k,v in w["target_presentation"]["relators"].items()}
    br={k:tuple((g.replace("x","m"),int(e)) for g,e in v)
        for k,v in b["borromean_filling"]["closure_relators"].items()}
    # Both directions: each candidate relator in <<Wirtinger>>, and vice versa.
    forward=search(br,wr,["m1","m2","m3"])
    reverse=search(wr,br,["m1","m2","m3"])
    cert=json.loads(CERT.read_text())
    assert not forward["all_targets_found"]
    assert reverse["hits"]["R1"] is None and reverse["hits"]["R2"] is None
    assert reverse["hits"]["R3"] is not None
    assert reverse["hits"]["R3"]["factors"] == [
        {"relator":"r2","sign":1,"conjugator":[["m3",1]]},
        {"relator":"r1","sign":1,"conjugator":[["m2",-1]]}
    ]
    assert cert["logical_conclusion"]["equality_of_normal_closures_proved"] is False
    result={"stage":376,"method":"products of <=2 conjugates; conjugator length <=1",
            "free_group_equality":"exact after free reduction; cyclic rotations allowed",
            "candidate_in_wirtinger_normal_closure":forward,
            "wirtinger_in_candidate_normal_closure":reverse,
            "mutual_inclusion_within_search_bound":
                forward["all_targets_found"] and reverse["all_targets_found"],
            "scope_limit":"A negative result is inconclusive: longer products, longer conjugators, Nielsen changes, or other identities may work.",
            "interpretation":"A positive result in both directions would prove equality of normal closures; this bounded search alone cannot prove inequality."}
    print(json.dumps(result,indent=2,sort_keys=True))
    assert forward["atom_count"]==42 and reverse["atom_count"]==42
    assert forward["ordered_two_factor_products"]==1764
    assert reverse["ordered_two_factor_products"]==1764

if __name__=="__main__": main()
