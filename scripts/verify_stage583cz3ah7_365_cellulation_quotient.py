#!/usr/bin/env python3
"""AH.7.365: explicit quotient of polygonal surface cellulations along boundary cycles.

This constructs the quotient CW cellulation (vertices, edges, faces), not a
ribbon-graph rotation system. Boundary cycles are oriented lists of (edge, sign).
"""
class UnionFind:
    def __init__(self, items):
        self.parent={x:x for x in items}
    def find(self,x):
        if x not in self.parent: raise ValueError(f"unknown vertex: {x}")
        if self.parent[x]!=x: self.parent[x]=self.find(self.parent[x])
        return self.parent[x]
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a!=b: self.parent[b]=a


def edge_ends(edge):
    if not isinstance(edge,(tuple,list)) or len(edge)!=2 or edge[0]==edge[1]:
        raise ValueError("each edge must have two distinct endpoints")
    return tuple(edge)


def oriented_ends(edges, ref):
    eid,sign=ref
    if eid not in edges or sign not in (-1,1):
        raise ValueError("invalid oriented edge reference")
    u,v=edge_ends(edges[eid])
    return (u,v) if sign==1 else (v,u)


def validate_surface(surface):
    required={"vertices","edges","faces","boundary_cycles"}
    if set(surface)!=required: raise ValueError("surface fields must be vertices, edges, faces, boundary_cycles")
    vertices=set(surface["vertices"]); edges=surface["edges"]
    if len(vertices)!=len(surface["vertices"]): raise ValueError("duplicate vertices")
    if len(edges)!=len(set(edges)): raise ValueError("duplicate edge identifiers")
    for eid,ends in edges.items():
        u,v=edge_ends(ends)
        if u not in vertices or v not in vertices: raise ValueError("edge endpoint is not a vertex")
    for face in surface["faces"]:
        if len(face)<3: raise ValueError("each face boundary needs at least three edges")
        walk=[oriented_ends(edges,ref) for ref in face]
        if any(walk[i][1]!=walk[(i+1)%len(walk)][0] for i in range(len(walk))):
            raise ValueError("face boundary is not a closed oriented walk")
    seen_boundary_edges=set()
    for cycle in surface["boundary_cycles"]:
        if len(cycle)<3: raise ValueError("boundary cycle needs at least three edges")
        walk=[oriented_ends(edges,ref) for ref in cycle]
        if any(walk[i][1]!=walk[(i+1)%len(walk)][0] for i in range(len(walk))):
            raise ValueError("boundary cycle is not a closed oriented walk")
        for eid,_ in cycle:
            if eid in seen_boundary_edges: raise ValueError("boundary edge appears in multiple boundary cycles")
            seen_boundary_edges.add(eid)
    return True


def glue_cellulations(A,B,cycle_a,cycle_b,offset=0):
    validate_surface(A); validate_surface(B)
    if set(A["vertices"]) & set(B["vertices"]):
        raise ValueError("vertex identifiers must be disjoint between patches")
    if set(A["edges"]) & set(B["edges"]):
        raise ValueError("edge identifiers must be disjoint between patches")
    if cycle_a not in A["boundary_cycles"] or cycle_b not in B["boundary_cycles"]:
        raise ValueError("selected cycles must be declared boundary components")
    ca,cb=cycle_a,cycle_b
    if len(ca)!=len(cb): raise ValueError("boundary cycles require a common subdivision")
    n=len(ca)
    if not isinstance(offset,int) or not 0<=offset<n: raise ValueError("invalid cyclic offset")
    uf=UnionFind(list(A["vertices"])+list(B["vertices"]))
    edge_pairs=[]
    used_a=set(); used_b=set()
    for i,(ea,sa) in enumerate(ca):
        eb,sb=cb[(offset-i)%n]
        if ea in used_a or eb in used_b: raise ValueError("boundary edge pairing is not bijective")
        used_a.add(ea); used_b.add(eb)
        a0,a1=oriented_ends(A["edges"],(ea,sa))
        b0,b1=oriented_ends(B["edges"],(eb,sb))
        # Boundary orientations are opposite under an orientation-reversing gluing.
        uf.union(a0,b1); uf.union(a1,b0)
        edge_pairs.append((ea,eb))
    if len(used_a)!=n or len(used_b)!=n: raise ValueError("incomplete edge pairing")

    vertices={uf.find(v) for v in list(A["vertices"])+list(B["vertices"])}
    all_edges={**A["edges"],**B["edges"]}
    # Identified boundary edge pairs become one quotient edge; all other edges survive.
    edge_representative={}
    for eid in all_edges: edge_representative[eid]=eid
    for ea,eb in edge_pairs: edge_representative[eb]=ea
    quotient_edges={}
    for eid,ends in all_edges.items():
        rep=edge_representative[eid]
        if rep in quotient_edges: continue
        u,v=(uf.find(x) for x in ends)
        if u==v: raise ValueError("quotient creates a loop edge; this minimal cellulation model disallows it")
        quotient_edges[rep]=(u,v)
    paired_b={eb for _,eb in edge_pairs}
    def remap_face(face, from_b=False):
        mapped=[]
        for eid,sign in face:
            if from_b and eid in paired_b:
                sign=-sign
            mapped.append((edge_representative[eid],sign))
        return mapped
    faces=[remap_face(face) for face in A["faces"]]
    faces.extend(remap_face(face, from_b=True) for face in B["faces"])
    remaining=[]
    for idx,cycles in enumerate((A["boundary_cycles"],B["boundary_cycles"])):
        selected=cycle_a if idx==0 else cycle_b
        for cyc in cycles:
            if cyc!=selected:
                remaining.append([(edge_representative[eid],(-sign if idx==1 and eid in paired_b else sign)) for eid,sign in cyc])
    chi=len(vertices)-len(quotient_edges)+len(faces)
    return {"vertices":len(vertices),"edges":len(quotient_edges),"faces":len(faces),
            "boundary_components":len(remaining),"euler_characteristic":chi,
            "remaining_boundary_cycles":remaining,"edge_pairs":edge_pairs,
            "quotient_vertices":sorted(vertices,key=str),
            "quotient_edges":quotient_edges,"face_boundaries":faces}


def square_disk(prefix):
    v=[f"{prefix}{i}" for i in range(4)]
    e={f"{prefix}e{i}":(v[i],v[(i+1)%4]) for i in range(4)}
    cyc=[(f"{prefix}e{i}",1) for i in range(4)]
    return {"vertices":v,"edges":e,"faces":[cyc],"boundary_cycles":[cyc]}


def verify():
    a,b=square_disk("a"),square_disk("b")
    result=glue_cellulations(a,b,a["boundary_cycles"][0],b["boundary_cycles"][0],offset=0)
    assert (result["vertices"],result["edges"],result["faces"])==(4,4,2)
    assert (result["boundary_components"],result["euler_characteristic"])==(0,2)
    return {"square_disk_gluing":{k:result[k] for k in
            ("vertices","edges","faces","boundary_components","euler_characteristic")},
            "expected":"sphere cellulation: V=4, E=4, F=2, chi=2",
            "scope":"explicit quotient cellulation; ribbon rotations are not reconstructed"}


if __name__=="__main__": print(verify())
