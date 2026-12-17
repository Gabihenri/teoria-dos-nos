#!/usr/bin/env python3
"""AH.7.367: ribbon patches, boundary cycles and Euler genus.

A ribbon patch is a finite rotation system (D, alpha, sigma).
Alpha pairs the two darts of each band; sigma gives cyclic vertex rotations.
For the thickened ribbon surface, cycles of phi = sigma o alpha are boundary
components. This models the surface before capping those components.
"""


def cycles_of(permutation):
    if set(permutation.values()) != set(permutation):
        raise ValueError("mapping is not a permutation of the dart set")
    unseen=set(permutation); cycles=[]
    while unseen:
        start=min(unseen,key=repr); x=start; cycle=[]
        while x in unseen:
            unseen.remove(x); cycle.append(x); x=permutation[x]
        if x!=start:
            raise ValueError("permutation orbit does not close")
        cycles.append(tuple(cycle))
    return tuple(cycles)


def permutation_from_cycles(cycles, darts, label):
    p={}
    for cycle in cycles:
        if not cycle:
            raise ValueError(f"{label} contains an empty cycle")
        for i,d in enumerate(cycle):
            if d not in darts:
                raise ValueError(f"{label} contains an unknown dart")
            if d in p:
                raise ValueError(f"{label} cycles overlap")
            p[d]=cycle[(i+1)%len(cycle)]
    if set(p)!=set(darts):
        raise ValueError(f"{label} cycles do not cover all darts")
    return p


def analyze_ribbon_patch(vertex_cycles, edge_pairs):
    if not vertex_cycles or not edge_pairs:
        raise ValueError("patch must contain at least one vertex and one edge")
    darts=[]
    for pair in edge_pairs:
        if len(pair)!=2 or pair[0]==pair[1]:
            raise ValueError("each edge must pair two distinct darts")
        darts.extend(pair)
    if len(darts)!=len(set(darts)):
        raise ValueError("each dart must belong to exactly one edge")
    D=set(darts)
    sigma=permutation_from_cycles(vertex_cycles,D,"vertex rotations")
    alpha={}
    for a,b in edge_pairs:
        alpha[a]=b; alpha[b]=a
    if set(alpha)!=D or any(alpha[alpha[d]]!=d or alpha[d]==d for d in D):
        raise ValueError("alpha must be a fixed-point-free involution")
    phi={d:sigma[alpha[d]] for d in D}
    vertex_orbits=cycles_of(sigma)
    boundary_orbits=cycles_of(phi)

    # Connectivity of the underlying graph, using vertex cycles as vertices.
    vertex_of={d:i for i,cyc in enumerate(vertex_orbits) for d in cyc}
    adjacency={i:set() for i in range(len(vertex_orbits))}
    for a,b in edge_pairs:
        u,v=vertex_of[a],vertex_of[b]
        adjacency[u].add(v); adjacency[v].add(u)
    seen={0}; stack=[0]
    while stack:
        u=stack.pop()
        for v in adjacency[u]-seen:
            seen.add(v); stack.append(v)
    if len(seen)!=len(vertex_orbits):
        raise ValueError("underlying ribbon graph must be connected")

    V=len(vertex_orbits); E=len(edge_pairs); b=len(boundary_orbits)
    chi=V-E
    numerator=2-b-chi
    if numerator<0 or numerator%2:
        raise ValueError("Euler data incompatible with a connected orientable surface")
    genus=numerator//2
    return {"darts":sorted(D,key=repr),"vertices":V,"edges":E,
            "boundary_components":b,"euler_characteristic":chi,"genus":genus,
            "alpha":alpha,"sigma":sigma,"phi":phi,
            "vertex_cycles":[list(c) for c in vertex_orbits],
            "boundary_cycles":[list(c) for c in boundary_orbits]}


def disk_patch():
    # One band joining two vertex discs: thickening is a disk.
    return analyze_ribbon_patch([("a",),("b",)],[("a","b")])


def annulus_patch():
    # One vertex disc with one untwisted loop band; alternating ends.
    return analyze_ribbon_patch([("a","b")],[("a","b")])


def verify():
    disk=disk_patch(); annulus=annulus_patch()
    assert (disk["vertices"],disk["edges"],disk["boundary_components"],
            disk["euler_characteristic"],disk["genus"])==(2,1,1,1,0)
    assert (annulus["vertices"],annulus["edges"],annulus["boundary_components"],
            annulus["euler_characteristic"],annulus["genus"])==(1,1,2,0,0)
    return {"disk":{k:disk[k] for k in
                    ("vertices","edges","boundary_components","euler_characteristic","genus")},
            "annulus":{k:annulus[k] for k in
                       ("vertices","edges","boundary_components","euler_characteristic","genus")},
            "convention":"phi = sigma o alpha; phi cycles are boundary components of the thickened ribbon graph",
            "scope":"connected orientable ribbon graph thickenings; boundary gluing is not yet implemented"}


if __name__=="__main__":
    print(verify())
