#!/usr/bin/env python3
"""Stage 378: bounded Nielsen-orbit comparison of the two marked relator systems.

Enumerates elementary Nielsen transformations of F_3 up to depth two.
Tests whether any transformed candidate relator is freely cyclically conjugate
to a Wirtinger relator or its inverse, with a bijection between the three
relators. This is a deliberately narrow necessary-witness search, not a
decision procedure for Nielsen/Andrews-Curtis equivalence.
"""
import itertools, json
from collections import deque
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
B=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
PREV=ROOT/"certificados/borromean_stage377_expanded_normal_closure_search.json"
CERT=ROOT/"certificados/borromean_stage378_bounded_nielsen_orbit.json"

def red(w):
    out=[]
    for a in w:
        if out and out[-1][0]==a[0] and out[-1][1]==-a[1]: out.pop()
        else: out.append(a)
    return tuple(out)
def inv(w): return tuple((g,-e) for g,e in reversed(w))
def mul(a,b): return red(tuple(a)+tuple(b))
def sub(word,basis):
    out=()
    for g,e in word:
        i=int(g[-1])-1
        piece=basis[i] if e==1 else inv(basis[i])
        out=mul(out,piece)
    return out
def rotations(w):
    w=red(w)
    return {w[i:]+w[:i] for i in range(len(w))} if w else {()}
def cyclic_match(a,b):
    return bool(rotations(a)&rotations(b)) or bool(rotations(a)&rotations(inv(b)))
def elementary(basis):
    out=[]
    # Inversions and swaps.
    for i in range(3):
        q=list(basis); q[i]=inv(q[i]); out.append(tuple(q))
    for i,j in itertools.combinations(range(3),2):
        q=list(basis); q[i],q[j]=q[j],q[i]; out.append(tuple(q))
    # Left/right multiplication by another basis element or its inverse.
    for i in range(3):
        for j in range(3):
            if i==j: continue
            for e in (-1,1):
                q=list(basis)
                q[i]=mul(basis[j] if e==1 else inv(basis[j]),basis[i])
                out.append(tuple(q))
                q=list(basis)
                q[i]=mul(basis[i],basis[j] if e==1 else inv(basis[j]))
                out.append(tuple(q))
    return out
def basis_key(b): return tuple(tuple(w) for w in b)
def main():
    w=json.loads(W.read_text()); b=json.loads(B.read_text()); prev=json.loads(PREV.read_text()); cert=json.loads(CERT.read_text())
    wr={k:tuple((g,int(e)) for g,e in v) for k,v in w["target_presentation"]["relators"].items()}
    br={k:tuple((g.replace("x","m"),int(e)) for g,e in v) for k,v in b["borromean_filling"]["closure_relators"].items()}
    identity=tuple(((f"m{i}",1),) for i in range(1,4))
    queue=deque([(identity,0)])
    seen={basis_key(identity)}
    depth_counts={0:1,1:0,2:0}
    hits=[]
    target_items=list(wr.items())
    candidate_items=list(br.items())
    while queue:
        basis,depth=queue.popleft()
        transformed={k:sub(v,basis) for k,v in br.items()}
        # A full relator-system match requires a bijection of the 3 relators.
        for perm in itertools.permutations(target_items):
            pairs=[]
            if all(cyclic_match(transformed[candidate_items[i][0]],perm[i][1]) for i in range(3)):
                hits.append({"depth":depth,"basis_images":{f"x{i+1}":[list(z) for z in basis[i]] for i in range(3)},
                             "relator_pairing":[[candidate_items[i][0],perm[i][0]] for i in range(3)]})
                break
        if depth==2: continue
        for nxt in elementary(basis):
            key=basis_key(nxt)
            if key not in seen:
                seen.add(key); depth_counts[depth+1]+=1; queue.append((nxt,depth+1))
    result={
      "stage":378,
      "method":"breadth-first bounded elementary Nielsen orbit in Aut(F3)",
      "elementary_moves":"invert a basis element; swap two; left/right multiply one basis element by another or its inverse",
      "max_nielsen_move_depth":2,
      "distinct_basis_automorphisms_tested":len(seen),
      "new_bases_by_depth":depth_counts,
      "candidate_relator_lengths_before":{k:len(v) for k,v in br.items()},
      "wirtinger_relator_lengths":{k:len(v) for k,v in wr.items()},
      "full_three_relator_cyclic_matches":hits,
      "full_marked_relator_match_found":bool(hits),
      "logical_limit":"No match within depth two does not rule out deeper Nielsen equivalence, Andrews-Curtis moves, or equality of normal closures.",
      "previous_stage":prev["stage"]
    }
    assert prev["stage"]==377 and len(seen)==645
    assert depth_counts=={0:1,1:30,2:614}
    assert not hits
    assert cert["stage"]==378 and cert["full_marked_relator_match_found"] is False
    assert cert["search"]["distinct_basis_automorphisms_tested"]==len(seen)
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__": main()
