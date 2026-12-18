#!/usr/bin/env python3
"""Audit sufficient combinatorial hypotheses for a marked disk patch."""
import json
from itertools import permutations
from pathlib import Path

FIXTURES = Path(__file__).resolve().parents[1] / "data" / "relative_boundary_fixtures_AH7_467.json"


def cycles_of(permutation, items):
    seen, cycles = set(), []
    for x in items:
        if x not in seen:
            cycle, y = [], x
            while y not in seen:
                seen.add(y); cycle.append(y); y = permutation[y]
            if y != x:
                raise ValueError("Malformed permutation cycle")
            cycles.append(cycle)
    return cycles


def validate(m):
    required = {"darts","alpha","sigma","boundary_cycle","boundary_labels","outer_face_dart"}
    if not isinstance(m,dict) or set(m)!=required:
        raise ValueError("Invalid marked-map schema")
    D=m["darts"]
    if not isinstance(D,list) or not D or len(set(D))!=len(D):
        raise ValueError("Darts must be nonempty and unique")
    S=set(D); a=m["alpha"]; s=m["sigma"]
    for name,p in (("alpha",a),("sigma",s)):
        if not isinstance(p,dict) or set(p)!=S or set(p.values())!=S:
            raise ValueError(f"{name} must be a permutation of all darts")
    if any(a[a[x]]!=x or a[x]==x for x in D):
        raise ValueError("alpha must be a fixed-point-free involution")
    vertices=cycles_of(s,D)
    v_of={d:i for i,c in enumerate(vertices) for d in c}
    edges=len(D)//2
    if len(D)%2:
        raise ValueError("Darts must be paired into edges")
    adjacency=[set() for _ in vertices]
    for d in D:
        adjacency[v_of[d]].add(v_of[a[d]])
    seen={0}; stack=[0]
    while stack:
        u=stack.pop()
        for v in adjacency[u]:
            if v not in seen: seen.add(v); stack.append(v)
    if len(seen)!=len(vertices):
        raise ValueError("Underlying graph must be connected")
    phi={d:s[a[d]] for d in D}
    faces=cycles_of(phi,D)
    boundary=m["boundary_cycle"]; labels=m["boundary_labels"]
    if not isinstance(boundary,list) or len(boundary)<3 or len(set(boundary))!=len(boundary) or any(d not in S for d in boundary):
        raise ValueError("Boundary must be a simple cycle of at least three darts")
    if not isinstance(labels,list) or len(labels)!=len(boundary) or len(set(labels))!=len(labels):
        raise ValueError("Every boundary vertex needs a unique label")
    boundary_vertices=[]
    for i,d in enumerate(boundary):
        prev=boundary[i-1]
        tail=v_of[d]
        head=v_of[a[d]]
        if head!=v_of[boundary[(i+1)%len(boundary)]]:
            raise ValueError("Boundary darts do not form a closed vertex cycle")
        if v_of[a[prev]]!=tail:
            raise ValueError("Consecutive boundary darts do not meet")
        boundary_vertices.append(tail)
    if len(set(boundary_vertices))!=len(boundary_vertices):
        raise ValueError("Boundary cycle is not vertex-simple")
    # The chosen orientation convention requires the boundary walk to be one phi-face cycle.
    outer=[c for c in faces if m["outer_face_dart"] in c]
    if len(outer)!=1 or len(outer[0])!=len(boundary) or set(outer[0])!=set(boundary):
        raise ValueError("Marked boundary cycle must be exactly the outer facial walk")
    V,E,F=len(vertices),edges,len(faces)
    chi=V-E+F
    if chi!=2:
        raise ValueError(f"Augmented map is not genus-zero: V-E+F={chi}, expected 2")
    return {"vertices":V,"edges":E,"faces":F,"chi":chi,"genus":0,
            "outer_face_cycle":outer[0],"boundary_labels":labels,"connected":True,
            "cellular_rotation_map":True,"simple_marked_boundary":True}


def marked_isomorphism(m1,m2):
    validate(m1); validate(m2)
    d1,d2=m1["darts"],m2["darts"]
    if len(d1)!=len(d2) or set(m1["boundary_labels"])!=set(m2["boundary_labels"]):
        return None
    # The labelled cyclic order is an invariant of the oriented boundary.
    l1,l2=m1["boundary_labels"],m2["boundary_labels"]
    if not any(all(l1[i]==l2[(i+k)%len(l2)] for i in range(len(l1))) for k in range(len(l2))):
        return None
    bmap1=dict(zip(l1,m1["boundary_cycle"]))
    bmap2=dict(zip(l2,m2["boundary_cycle"]))
    fixed={bmap1[label]:bmap2[label] for label in l1}
    rest1=[d for d in d1 if d not in fixed]
    rest2=[d for d in d2 if d not in fixed.values()]
    a1,a2=m1["alpha"],m2["alpha"]; s1,s2=m1["sigma"],m2["sigma"]
    outer2=set(validate(m2)["outer_face_cycle"])
    for p in permutations(rest2):
        f=dict(fixed); f.update(zip(rest1,p))
        if f[m1["outer_face_dart"]] not in outer2:
            continue
        if all(f[a1[d]]==a2[f[d]] and f[s1[d]]==s2[f[d]] for d in d1):
            return f
    return None


def certify(m1,m2):
    return {"before":validate(m1),"after":validate(m2),
            "relative_boundary_isomorphism":marked_isomorphism(m1,m2),
            "certified":marked_isomorphism(m1,m2) is not None,
            "scope":"connected genus-zero cellular rotation maps with a simple marked outer facial cycle"}


def main():
    data=json.loads(FIXTURES.read_text())
    assert data["fixtures_are_synthetic"] is True
    pair=data["equivalent_pair"]
    assert certify(pair["before"],pair["after"])["certified"] is pair["expected"]
    try:
        validate(data["invalid_outer_face"])
    except ValueError as e:
        assert "outer facial walk" in str(e)
    else:
        raise AssertionError("An incorrectly marked outer face was accepted")
    print("Validated equivalent disk-patch pair and rejected invalid outer-face marking.")


if __name__=="__main__": main()
