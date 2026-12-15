#!/usr/bin/env python3
"""Stage 379: bounded Andrews-Curtis search between two 3-relator systems.

States are triples of words in F3, quotiented by relator permutation,
individual inversion, and free conjugacy (cyclic reduction/rotation).
Elementary AC moves replace one relator by its left or right product with
another relator or its inverse. Breadth-first search is run to depth two
from each presentation; an intersection gives an explicit path of at most
four elementary moves. Failure is only a bounded-search result.
"""
import json
from collections import deque
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
B=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
PREV=ROOT/"certificados/borromean_stage378_bounded_nielsen_orbit.json"
CERT=ROOT/"certificados/borromean_stage379_bounded_andrews_curtis.json"

def red(w):
    out=[]
    for a in w:
        if out and out[-1][0]==a[0] and out[-1][1]==-a[1]: out.pop()
        else: out.append(a)
    return tuple(out)
def inv(w): return tuple((g,-e) for g,e in reversed(w))
def mul(a,b): return red(tuple(a)+tuple(b))
def rotations(w):
    w=red(w)
    return {w[i:]+w[:i] for i in range(len(w))} if w else {()}
def class_key(w):
    candidates=rotations(w)|rotations(inv(w))
    return min(candidates)
def state_key(state):
    return tuple(sorted(class_key(w) for w in state))
def moves(state):
    out=[]
    for i in range(3):
        for j in range(3):
            if i==j: continue
            for sign in (-1,1):
                factor=state[j] if sign==1 else inv(state[j])
                for side in ("right","left"):
                    q=list(state)
                    q[i]=mul(state[i],factor) if side=="right" else mul(factor,state[i])
                    out.append((tuple(q),{"replace":i,"by":j,"sign":sign,"side":side}))
    return out
def bfs(start,max_depth=2):
    start_key=state_key(start)
    paths={start_key:[]}
    words={start_key:start}
    depth={start_key:0}
    queue=deque([start_key])
    while queue:
        key=queue.popleft()
        d=depth[key]
        if d==max_depth: continue
        for nxt,move in moves(words[key]):
            nk=state_key(nxt)
            if nk not in paths:
                paths[nk]=paths[key]+[move]
                words[nk]=nxt
                depth[nk]=d+1
                queue.append(nk)
    return paths,words,depth
def main():
    w=json.loads(W.read_text()); b=json.loads(B.read_text()); prev=json.loads(PREV.read_text())
    target=tuple(tuple((g,int(e)) for g,e in w["target_presentation"]["relators"][k]) for k in ("R1","R2","R3"))
    candidate=tuple(tuple((g.replace("x","m"),int(e)) for g,e in b["borromean_filling"]["closure_relators"][k]) for k in ("r1","r2","r3"))
    left,lwords,ldepth=bfs(candidate,2)
    right,rwords,rdepth=bfs(target,2)
    common=set(left)&set(right)
    witness=None
    if common:
        key=min(common,key=lambda k:(len(left[k])+len(right[k]),k))
        witness={"candidate_to_meeting_state":left[key],
                 "wirtinger_to_meeting_state":right[key],
                 "total_moves":len(left[key])+len(right[key])}
    result={
      "stage":379,
      "method":"bidirectional breadth-first bounded Andrews-Curtis search",
      "state_equivalence":"permutation of relators, inversion of each relator, and free conjugacy of each relator",
      "elementary_moves":"replace relator i by relator_i * relator_j^(+/-1) or relator_j^(+/-1) * relator_i, for i != j",
      "max_depth_each_side":2,
      "candidate_states":len(left),
      "wirtinger_states":len(right),
      "candidate_states_by_depth":{str(d):sum(x==d for x in ldepth.values()) for d in range(3)},
      "wirtinger_states_by_depth":{str(d):sum(x==d for x in rdepth.values()) for d in range(3)},
      "intersection_count":len(common),
      "explicit_ac_path":witness,
      "bounded_ac_equivalence_found":witness is not None,
      "logical_limit":"No intersection through depth two on each side does not disprove Andrews-Curtis equivalence or equality of normal closures.",
      "previous_stage":prev["stage"]
    }
    assert prev["stage"]==378
    cert=json.loads(CERT.read_text())
    assert cert["stage"]==379
    assert cert["search"]["candidate_states"]==len(left) and cert["search"]["wirtinger_states"]==len(right)
    assert cert["search"]["intersection_count"]==len(common)
    assert cert["bounded_ac_equivalence_found"]==(witness is not None)
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__": main()
