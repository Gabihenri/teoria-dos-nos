#!/usr/bin/env python3
"""AH.7.363: extract genuine boundary cycles of an orientable ribbon graph."""
from collections import deque


def cycles(p):
    if set(p.values()) != set(p) or len(p) != len(set(p)):
        raise ValueError("mapping must be a permutation of its dart set")
    unseen=set(p); out=[]
    while unseen:
        start=min(unseen); x=start; cyc=[]
        while x in unseen:
            unseen.remove(x); cyc.append(x); x=p[x]
        if x!=start:
            raise ValueError("permutation does not close into cycles")
        out.append(tuple(cyc))
    return tuple(out)


def analyze_ribbon_graph(edge_pairs, rotations):
    darts=[d for edge in edge_pairs for d in edge]
    if not darts or len(darts)!=len(set(darts)):
        raise ValueError("darts must be nonempty and unique")
    if set(darts)!={d for r in rotations.values() for d in r}:
        raise ValueError("edge and vertex dart sets must agree")
    alpha={}
    for a,b in edge_pairs:
        if a==b: raise ValueError("edge involution has no fixed points")
        alpha[a]=b; alpha[b]=a
    sigma={}; owner={}
    for vertex,rotation in rotations.items():
        if len(rotation)<1 or len(set(rotation))!=len(rotation):
            raise ValueError("each vertex needs a nonempty cyclic rotation")
        for i,d in enumerate(rotation):
            if d in owner: raise ValueError("dart belongs to multiple vertices")
            owner[d]=vertex; sigma[d]=rotation[(i+1)%len(rotation)]
    phi={d:sigma[alpha[d]] for d in darts}
    boundary=cycles(phi)
    adjacency={v:set() for v in rotations}
    for a,b in edge_pairs:
        u,v=owner[a],owner[b]; adjacency[u].add(v); adjacency[v].add(u)
    unseen=set(rotations); comps=[]
    while unseen:
        root=min(unseen); unseen.remove(root); q=deque([root]); comp=[]
        while q:
            u=q.popleft(); comp.append(u)
            for v in adjacency[u]:
                if v in unseen: unseen.remove(v); q.append(v)
        comps.append(tuple(sorted(comp)))
    V,E,C=len(rotations),len(edge_pairs),len(comps)
    chi=V-E
    b=len(boundary)
    numerator=2*C-b-chi
    if numerator<0 or numerator%2:
        raise ValueError("rotation system does not yield an orientable ribbon surface with integral genus")
    genus=numerator//2
    return {"vertices":V,"edges":E,"components":C,"euler_characteristic":chi,
            "boundary_components":b,"genus":genus,
            "alpha":alpha,"sigma":sigma,"phi":phi,
            "boundary_cycles":[list(c) for c in boundary]}


def fixtures():
    # One loop: its regular neighbourhood is an annulus.
    annulus=analyze_ribbon_graph([("a","b")],{"v":["a","b"]})
    # Two-loop bouquet with interlaced edge pairing: one boundary, genus one.
    torus_with_disk_removed=analyze_ribbon_graph(
        [("a","c"),("b","d")],{"v":["a","b","c","d"]})
    # Two-loop bouquet with non-interlaced pairing: three boundaries, genus zero.
    planar_three_boundary=analyze_ribbon_graph(
        [("a","b"),("c","d")],{"v":["a","b","c","d"]})
    assert (annulus["euler_characteristic"],annulus["boundary_components"],annulus["genus"])==(0,2,0)
    assert (torus_with_disk_removed["euler_characteristic"],torus_with_disk_removed["boundary_components"],torus_with_disk_removed["genus"])==(-1,1,1)
    assert (planar_three_boundary["euler_characteristic"],planar_three_boundary["boundary_components"],planar_three_boundary["genus"])==(-1,3,0)
    return {"annulus":annulus,"once_punctured_torus":torus_with_disk_removed,
            "sphere_with_three_disks_removed":planar_three_boundary}


def verify():
    f=fixtures()
    for name,result in f.items():
        assert result["euler_characteristic"]==2*result["components"]-2*result["genus"]-result["boundary_components"]
        assert all(len(c)>0 for c in result["boundary_cycles"])
    return {"fixtures":{k:{x:v for x,v in val.items() if x not in ("alpha","sigma","phi","boundary_cycles")} for k,val in f.items()},
            "boundary_permutation":"phi = sigma o alpha",
            "surface_euler":"chi = V - E",
            "classification":"chi = 2C - 2g - b",
            "scope":"Exact boundary-cycle extraction for finite orientable ribbon graphs. No boundary gluing operation or knot invariant is implemented in this stage."}


if __name__=="__main__":
    print(verify())
