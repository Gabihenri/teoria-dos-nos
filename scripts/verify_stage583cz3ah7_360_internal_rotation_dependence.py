#!/usr/bin/env python3
"""AH.7.360: same labelled boundary interface, different internal rotations."""
from itertools import combinations, permutations
from collections import Counter


def cycles_of(permutation):
    unseen=set(permutation); cycles=[]
    while unseen:
        start=min(unseen); current=start; cycle=[]
        while current in unseen:
            unseen.remove(current); cycle.append(current)
            current=permutation[current]
        if current!=start:
            raise ValueError("face map is not a permutation")
        cycles.append(tuple(cycle))
    return tuple(cycles)


def inspect_closed_map(edges, rotations):
    edges=[tuple(e) for e in edges]
    darts=[d for e in edges for d in e]
    if not darts or len(darts)!=len(set(darts)):
        raise ValueError("edge darts must be unique and nonempty")
    if set(darts)!={d for r in rotations.values() for d in r}:
        raise ValueError("every dart must occur in exactly one rotation")
    alpha={}
    for a,b in edges:
        if a==b: raise ValueError("edge involution has a fixed point")
        alpha[a]=b; alpha[b]=a
    sigma={}; dart_vertex={}
    for vertex,rotation in rotations.items():
        if not rotation or len(rotation)!=len(set(rotation)):
            raise ValueError("invalid cyclic rotation")
        for i,dart in enumerate(rotation):
            if dart in dart_vertex: raise ValueError("dart occurs at multiple vertices")
            dart_vertex[dart]=vertex
            sigma[dart]=rotation[(i+1)%len(rotation)]
    phi={d:sigma[alpha[d]] for d in darts}
    faces=cycles_of(phi)
    adjacency={v:set() for v in rotations}
    for a,b in edges:
        va,vb=dart_vertex[a],dart_vertex[b]
        adjacency[va].add(vb); adjacency[vb].add(va)
    unseen=set(rotations); components=[]
    while unseen:
        root=min(unseen); unseen.remove(root); stack=[root]; comp=[]
        while stack:
            v=stack.pop(); comp.append(v)
            for w in adjacency[v]:
                if w in unseen: unseen.remove(w); stack.append(w)
        components.append(comp)
    V,E,F,C=len(rotations),len(edges),len(faces),len(components)
    numerator=2*C-(V-E+F)
    if numerator<0 or numerator%2:
        raise ValueError("invalid orientable genus parity")
    genus=numerator//2
    return {"V":V,"E":E,"F_boundary":F,"C":C,"chi":V-E+F,
            "genus":genus,"face_cycles":[list(c) for c in faces]}


def patch(rotations):
    # The declared interface is the same ordered label list in both examples.
    return {"rotations":rotations,"interface_order":["a0","a1","a2","a3"],
            "internal_edges":[("x","y")]}


def glue_to_disk(p):
    disk={"D":["d0","d1","d2","d3"]}
    edges=list(p["internal_edges"])+[(f"a{i}",f"d{i}") for i in range(4)]
    rotations=dict(p["rotations"]); rotations.update(disk)
    return inspect_closed_map(edges,rotations)


def examples():
    planar_patch=patch({"U":["a0","x","a1"],"V":["a2","y","a3"]})
    genus_one_patch=patch({"U":["a0","a1","x"],"V":["a2","a3","y"]})
    a=glue_to_disk(planar_patch); b=glue_to_disk(genus_one_patch)
    assert planar_patch["interface_order"]==genus_one_patch["interface_order"]
    assert a["genus"]==0 and b["genus"]==1
    return {"same_interface_order":planar_patch["interface_order"],
            "same_internal_graph":"two vertices joined by one internal edge",
            "same_gluing":"a_i paired with d_i for i=0,1,2,3",
            "planar_internal_rotation":{"U":["a0","x","a1"],"V":["a2","y","a3"]},
            "planar_result":a,
            "genus_one_internal_rotation":{"U":["a0","a1","x"],"V":["a2","a3","y"]},
            "genus_one_result":b}


def enumerate_internal_rotations():
    labels=["a0","a1","a2","a3"]
    counts=Counter(); total=0
    for subset in combinations(labels,2):
        other=[x for x in labels if x not in subset]
        for r1 in permutations(list(subset)+["x"]):
            for r2 in permutations(other+["y"]):
                p=patch({"U":list(r1),"V":list(r2)})
                result=glue_to_disk(p)
                counts[result["genus"]]+=1; total+=1
    return {"total":total,"counts_by_genus":dict(sorted(counts.items()))}


def verify():
    ex=examples(); enum=enumerate_internal_rotations()
    assert enum=={"total":216,"counts_by_genus":{0:36,1:180}}
    return {"counterexample":ex,"exhaustive_internal_rotation_count":enum,
            "conclusion":"The labelled interface order and abstract internal graph alone do not determine the genus after gluing; internal cyclic rotations matter.",
            "scope":"Finite counterexample for two internal trivalent vertices, one internal edge, and a fixed one-vertex 4-dart disk patch. The listed interface order is an external labelled order, not asserted to be the induced boundary cycle of a general ribbon surface."}


if __name__=="__main__":
    print(verify())
