#!/usr/bin/env python3
"""AH.7.358: enumerate orientable genus induced by boundary-dart pairings."""
from itertools import permutations


def cycles_of(p):
    unseen=set(p); cycles=[]
    while unseen:
        start=min(unseen); cur=start; cyc=[]
        while cur in unseen:
            unseen.remove(cur); cyc.append(cur); cur=p[cur]
        if cur != start:
            raise ValueError("face map is not a permutation")
        cycles.append(tuple(cyc))
    return tuple(cycles)


def component_count(vertices, edges):
    adj={v:set() for v in vertices}
    for a,b in edges:
        adj[a].add(b); adj[b].add(a)
    unseen=set(vertices); count=0
    while unseen:
        count+=1; stack=[unseen.pop()]
        while stack:
            v=stack.pop()
            for w in adj[v]:
                if w in unseen:
                    unseen.remove(w); stack.append(w)
    return count


def analyze_closed_rotation_system(edges, rotations):
    edges=[tuple(e) for e in edges]
    darts=[d for e in edges for d in e]
    if len(darts)!=len(set(darts)) or not darts:
        raise ValueError("edge darts must be unique and nonempty")
    if set(darts)!={d for r in rotations.values() for d in r}:
        raise ValueError("every dart must occur in exactly one vertex rotation")
    alpha={}
    for a,b in edges:
        if a==b: raise ValueError("alpha must be fixed-point-free")
        alpha[a]=b; alpha[b]=a
    sigma={}
    dart_vertex={}
    for v,r in rotations.items():
        if not r or len(set(r))!=len(r): raise ValueError("invalid vertex rotation")
        for i,d in enumerate(r):
            if d in dart_vertex: raise ValueError("dart repeated between rotations")
            dart_vertex[d]=v; sigma[d]=r[(i+1)%len(r)]
    phi={d:sigma[alpha[d]] for d in darts}
    faces=cycles_of(phi)
    vertices=set(rotations)
    C=component_count(vertices,edges_as_vertices(edges,dart_vertex))
    V,E,F=len(vertices),len(edges),len(faces)
    chi=V-E+F
    numerator=2*C-chi
    if numerator<0 or numerator%2:
        raise ValueError("rotation system does not define an orientable closed surface")
    genus=numerator//2
    return {"V":V,"E":E,"C":C,"F_boundary":F,"chi":chi,"genus":genus,
            "face_cycles":[list(x) for x in faces]}


def edges_as_vertices(edges, dart_vertex):
    return [(dart_vertex[a],dart_vertex[b]) for a,b in edges]


def four_dart_patch(prefix):
    ds=[prefix+str(i) for i in range(4)]
    return {"vertex":prefix+"v","rotation":ds,"boundary":ds,
            "crossing_pairs":[(ds[0],ds[2]),(ds[1],ds[3])]}


def glue_two_four_dart_patches(left,right,matching):
    L=set(left["boundary"]); R=set(right["boundary"])
    pairs=[tuple(p) for p in matching]
    if len(pairs)!=4 or {a for a,b in pairs}!=L or {b for a,b in pairs}!=R:
        raise ValueError("matching must be a bijection between the two boundaries")
    if len({a for a,b in pairs})!=4 or len({b for a,b in pairs})!=4:
        raise ValueError("boundary matching repeats a dart")
    edges=pairs
    rotations={left["vertex"]:left["rotation"],right["vertex"]:right["rotation"]}
    return analyze_closed_rotation_system(edges,rotations)


def enumerate_pairings():
    left=four_dart_patch("l"); right=four_dart_patch("r")
    results=[]
    for perm in permutations(right["boundary"]):
        matching=list(zip(left["boundary"],perm))
        stats=glue_two_four_dart_patches(left,right,matching)
        results.append({"matching":[list(p) for p in matching],**stats})
    counts={}
    for row in results:
        g=row["genus"]; counts[g]=counts.get(g,0)+1
    return {"total_pairings":len(results),"counts_by_genus":counts,
            "planar_pairings":[r["matching"] for r in results if r["genus"]==0],
            "positive_genus_pairings":[r["matching"] for r in results if r["genus"]>0],
            "all_results":results}


def verify():
    result=enumerate_pairings()
    assert result["total_pairings"]==24
    assert result["counts_by_genus"]=={0:4,1:20}
    assert all(len(p)==4 for p in result["planar_pairings"])
    assert all(len(p)==4 for p in result["positive_genus_pairings"])
    return {"total_boundary_bijections":24,"planar":4,"genus_one":20,
            "criterion":"For this fixed two-vertex, four-edge fixture, genus is computed by g=(2C-(V-E+F_boundary))/2.",
            "scope":"Exhaustive classification for one pair of 4-valent patches with fixed cyclic orders; not a universal criterion for arbitrary patches."}


if __name__=="__main__":
    print(verify())
