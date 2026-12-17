#!/usr/bin/env python3
"""AH.7.366: reconstruct a combinatorial map from an oriented closed cellulation.

Convention: darts are oriented edge incidences; alpha reverses a dart.
The supplied oriented face walks define phi, and sigma = phi o alpha.
"""
from collections import deque
import importlib.util
from pathlib import Path


def permutation_cycles(p):
    if set(p.values()) != set(p) or len(p) != len(set(p)):
        raise ValueError("mapping is not a permutation")
    unseen=set(p); result=[]
    while unseen:
        start=min(unseen,key=repr); x=start; cycle=[]
        while x in unseen:
            unseen.remove(x); cycle.append(x); x=p[x]
        if x!=start: raise ValueError("permutation orbit did not close")
        result.append(tuple(cycle))
    return tuple(result)


def dart_tail(d, edges):
    u,v=edges[d[0]]
    return u if d[1]==1 else v


def reconstruct_ribbon_map(vertices, edges, face_boundaries):
    V=set(vertices)
    if len(V)!=len(vertices): raise ValueError("duplicate vertex identifiers")
    if not edges or not face_boundaries: raise ValueError("closed cellulation needs edges and faces")
    for eid,(u,v) in edges.items():
        if u not in V or v not in V or u==v:
            raise ValueError("invalid edge endpoints")
    darts={(eid,sign) for eid in edges for sign in (1,-1)}
    alpha={(eid,sign):(eid,-sign) for eid in edges for sign in (1,-1)}
    phi={}; occurrence=[]
    for face in face_boundaries:
        if len(face)<3: raise ValueError("face boundary must have at least three sides")
        walk=[]
        for eid,sign in face:
            if eid not in edges or sign not in (-1,1):
                raise ValueError("invalid face dart")
            u,v=edges[eid]
            walk.append((u,v) if sign==1 else (v,u))
        if any(walk[i][1]!=walk[(i+1)%len(walk)][0] for i in range(len(walk))):
            raise ValueError("face boundary is not a closed oriented walk")
        ds=[(eid,sign) for eid,sign in face]
        for i,d in enumerate(ds):
            if d in phi: raise ValueError("oriented dart occurs in more than one face")
            phi[d]=ds[(i+1)%len(ds)]
            occurrence.append(d)
    if set(phi)!=darts:
        raise ValueError("closed surface requires every oriented dart to occur in exactly one face")
    sigma={d:phi[alpha[d]] for d in darts}
    # A vertex rotation must send an outgoing dart to another dart leaving its head.
    def tail(d): return dart_tail(d, edges)
    def head(d):
        u,v=edges[d[0]]
        return v if d[1]==1 else u
    if any(tail(sigma[d])!=tail(d) for d in darts):
        raise ValueError("induced sigma does not preserve vertex incidence")
    vertex_rotations=permutation_cycles(sigma)
    if any(len({tail(d) for d in cyc})!=1 for cyc in vertex_rotations):
        raise ValueError("sigma cycle mixes vertices")
    face_cycles=permutation_cycles(phi)
    boundary_perm={d:sigma[alpha[d]] for d in darts}
    boundary_cycles=permutation_cycles(boundary_perm)
    # Connectivity of the 1-skeleton.
    adjacency={v:set() for v in V}
    for u,v in edges.values():
        adjacency[u].add(v); adjacency[v].add(u)
    unseen=set(V); components=0
    while unseen:
        components+=1; root=next(iter(unseen)); unseen.remove(root); q=deque([root])
        while q:
            u=q.popleft()
            for v in adjacency[u]:
                if v in unseen: unseen.remove(v); q.append(v)
    chi=len(V)-len(edges)+len(face_cycles)
    numerator=2*components-chi
    if numerator<0 or numerator%2: raise ValueError("Euler data incompatible with orientable closed surface")
    genus=numerator//2
    return {"vertices":len(V),"edges":len(edges),"faces":len(face_cycles),
            "components":components,"euler_characteristic":chi,"genus":genus,
            "alpha":alpha,"sigma":sigma,"phi":phi,"edge_endpoints":dict(edges),
            "vertex_rotations":[list(c) for c in vertex_rotations],
            "face_cycles":[list(c) for c in face_cycles],
            "ribbon_boundary_cycles":[list(c) for c in boundary_cycles]}


def square_disk(prefix):
    v=[f"{prefix}{i}" for i in range(4)]
    e={f"{prefix}e{i}":(v[i],v[(i+1)%4]) for i in range(4)}
    cyc=[(f"{prefix}e{i}",1) for i in range(4)]
    return {"vertices":v,"edges":e,"faces":[cyc],"boundary_cycles":[cyc]}


def sphere_from_two_squares():
    dep=Path(__file__).resolve().parent/"verify_stage583cz3ah7_365_cellulation_quotient.py"
    spec=importlib.util.spec_from_file_location("ah7365_dependency",dep)
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    a,b=square_disk("a"),square_disk("b")
    q=module.glue_cellulations(a,b,a["boundary_cycles"][0],b["boundary_cycles"][0])
    return reconstruct_ribbon_map(q["quotient_vertices"],q["quotient_edges"],q["face_boundaries"])


def verify():
    r=sphere_from_two_squares()
    assert (r["vertices"],r["edges"],r["faces"],r["genus"])==(4,4,2,0)
    assert len(r["vertex_rotations"])==4
    assert len(r["ribbon_boundary_cycles"])==2
    return {"sphere_reconstruction":{k:r[k] for k in
            ("vertices","edges","faces","euler_characteristic","genus")},
            "vertex_rotation_count":len(r["vertex_rotations"]),
            "ribbon_boundary_cycle_count":len(r["ribbon_boundary_cycles"]),
            "convention":"phi_face from oriented faces; sigma=phi_face o alpha; ribbon boundary permutation=sigma o alpha",
            "scope":"reconstructs a combinatorial map from an oriented closed cellulation; only tested on the sphere fixture"}


if __name__=="__main__": print(verify())
