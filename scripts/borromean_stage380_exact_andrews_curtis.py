#!/usr/bin/env python3
"""Stage 380: exact-state Andrews-Curtis BFS to depth three.

Unlike Stage 379, this search does NOT quotient intermediate triples by
independent conjugacy/inversion/permutation: those identifications are
Andrews-Curtis moves, but collapsing them before subsequent products can
lose valid transition paths. Every elementary move is recorded explicitly.
"""
import json
from collections import deque
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
W=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
B=ROOT/"certificados/borromean_stage373_braid_axis_peripheral_group.json"
PREV=ROOT/"certificados/borromean_stage379_bounded_andrews_curtis.json"
CERT=ROOT/"certificados/borromean_stage380_exact_andrews_curtis_depth3.json"

def red(w):
    out=[]
    for a in w:
        if out and out[-1][0]==a[0] and out[-1][1]==-a[1]: out.pop()
        else: out.append(a)
    return tuple(out)
def inv(w): return tuple((g,-e) for g,e in reversed(w))
def mul(a,b): return red(a+b)
def moves(state):
    out=[]
    # Invert a relator.
    for i in range(3):
        q=list(state); q[i]=inv(state[i])
        out.append((tuple(q),{"type":"invert","i":i}))
    # Permute two relators.
    for i in range(3):
        for j in range(i+1,3):
            q=list(state); q[i],q[j]=q[j],q[i]
            out.append((tuple(q),{"type":"swap","i":i,"j":j}))
    # AC multiplication on either side by another relator or its inverse.
    for i in range(3):
        for j in range(3):
            if i==j: continue
            for sign in (-1,1):
                factor=state[j] if sign==1 else inv(state[j])
                for side in ("right","left"):
                    q=list(state)
                    q[i]=mul(state[i],factor) if side=="right" else mul(factor,state[i])
                    out.append((tuple(q),{"type":"multiply","i":i,"j":j,"sign":sign,"side":side}))
    # Conjugate a relator by one free generator or its inverse.
    gens=("m1","m2","m3")
    for i in range(3):
        for g in gens:
            for sign in (-1,1):
                u=((g,sign),)
                q=list(state); q[i]=mul(mul(u,state[i]),inv(u))
                out.append((tuple(q),{"type":"conjugate","i":i,"by":[g,sign]}))
    return out
def bfs(start,max_depth=3):
    paths={start:[]}; depth={start:0}; queue=deque([start])
    while queue:
        state=queue.popleft(); d=depth[state]
        if d==max_depth: continue
        for nxt,move in moves(state):
            if nxt not in paths:
                paths[nxt]=paths[state]+[move]
                depth[nxt]=d+1; queue.append(nxt)
    return paths,depth
def main():
    w=json.loads(W.read_text()); b=json.loads(B.read_text()); prev=json.loads(PREV.read_text())
    target=tuple(tuple((g,int(e)) for g,e in w["target_presentation"]["relators"][k]) for k in ("R1","R2","R3"))
    candidate=tuple(tuple((g.replace("x","m"),int(e)) for g,e in b["borromean_filling"]["closure_relators"][k]) for k in ("r1","r2","r3"))
    left,ld=bfs(candidate,3); right,rd=bfs(target,3)
    common=set(left)&set(right); witness=None
    if common:
        key=min(common,key=lambda k:(len(left[k])+len(right[k]),k))
        witness={"candidate_to_meeting_state":left[key],"wirtinger_to_meeting_state":right[key],"total_moves":len(left[key])+len(right[key])}
    result={"stage":380,"method":"bidirectional BFS on exact ordered triples in F3",
      "max_depth_each_side":3,
      "moves":["invert one relator","swap two relators","multiply one relator on left/right by another relator or its inverse","conjugate one relator by one generator or its inverse"],
      "intermediate_state_quotient":"none; exact ordered triples retained to avoid collapsing representatives before multiplication",
      "candidate_states":len(left),"wirtinger_states":len(right),
      "candidate_states_by_depth":{str(d):sum(v==d for v in ld.values()) for d in range(4)},
      "wirtinger_states_by_depth":{str(d):sum(v==d for v in rd.values()) for d in range(4)},
      "intersection_count":len(common),"explicit_ac_path":witness,
      "bounded_ac_equivalence_found":witness is not None,
      "logical_limit":"No intersection at depth at most three on each side does not disprove Andrews-Curtis equivalence or equality of normal closures.",
      "previous_stage":prev["stage"]}
    assert prev["stage"]==379
    print(json.dumps(result,indent=2,sort_keys=True))
    cert=json.loads(CERT.read_text())
    assert cert["stage"]==380
    assert cert["candidate_states"]==len(left) and cert["wirtinger_states"]==len(right)
    assert cert["intersection_count"]==len(common)
    assert cert["candidate_states_by_depth"]==result["candidate_states_by_depth"]
    assert cert["wirtinger_states_by_depth"]==result["wirtinger_states_by_depth"]
    assert cert["bounded_ac_equivalence_found"]==(witness is not None)
if __name__=="__main__": main()
