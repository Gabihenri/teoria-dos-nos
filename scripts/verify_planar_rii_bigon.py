#!/usr/bin/env python3
"""Check a supplied combinatorial certificate for a planar RII bigon.

A diagram is encoded as a rotation system: each dart is a half-edge at a
vertex, edge_pairs glue darts, and each crossing has two opposite strand
pairs plus its declared over-strand and sign. This validates the supplied
planar-map and bigon bookkeeping; it does not infer crossing signs from
oriented edge directions, certify oriented strand flow, or transcribe a
paper figure. A caller must supply independently justified oriented data.
"""
from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class Crossing:
    vertex: str
    cyclic_darts: tuple[str, str, str, str]
    strand_by_dart: tuple[str, str, str, str]
    over_strand: str
    sign: int

@dataclass(frozen=True)
class BigonCertificate:
    edge_pairs: tuple[tuple[str, str], ...]
    crossings: tuple[Crossing, Crossing]
    rotation: tuple[tuple[str, tuple[str, ...]], ...]

def _cycles(permutation: dict[str, str]) -> list[tuple[str, ...]]:
    unseen=set(permutation); result=[]
    while unseen:
        start=next(iter(unseen)); cur=start; cyc=[]
        while cur in unseen:
            unseen.remove(cur); cyc.append(cur); cur=permutation[cur]
        if cur != start:
            raise ValueError("face permutation is not a disjoint cycle decomposition")
        result.append(tuple(cyc))
    return result

def validate_bigon(cert: BigonCertificate) -> list[str]:
    errors=[]
    if not isinstance(cert, BigonCertificate):
        return ["certificate must be a BigonCertificate"]
    if not isinstance(cert.crossings, tuple) or len(cert.crossings)!=2:
        return ["certificate must contain exactly two crossings"]
    if not isinstance(cert.edge_pairs, tuple) or not isinstance(cert.rotation, tuple):
        return ["edge_pairs and rotation must be tuples"]
    a,b=cert.crossings
    if not all(isinstance(c, Crossing) for c in (a,b)):
        return ["both crossing records must be Crossing instances"]
    if not all(isinstance(c.vertex, str) and c.vertex.strip() for c in (a,b)):
        return ["crossing vertex IDs must be non-empty strings"]
    if a.vertex==b.vertex:
        errors.append("bigon crossings must be distinct")
    edge_map={}
    for pair in cert.edge_pairs:
        if (not isinstance(pair, tuple) or len(pair)!=2
                or not all(isinstance(d, str) and d.strip() for d in pair)
                or pair[0]==pair[1]):
            errors.append("each edge must pair two distinct non-empty string darts")
            continue
        if pair[0] in edge_map or pair[1] in edge_map:
            errors.append("a dart is paired by more than one edge")
            continue
        edge_map[pair[0]]=pair[1]; edge_map[pair[1]]=pair[0]
    if not all(isinstance(row, tuple) and len(row)==2 for row in cert.rotation):
        return errors + ["each rotation row must be a (vertex, darts) tuple"]
    if not all(isinstance(v, str) and v.strip() and isinstance(ds, tuple)
               and all(isinstance(d, str) and d.strip() for d in ds)
               for v,ds in cert.rotation):
        return errors + ["rotation vertices and darts must be non-empty strings in tuples"]
    if len({v for v,_ in cert.rotation}) != len(cert.rotation):
        errors.append("rotation system repeats a vertex")
    rotation_darts=[d for _,ds in cert.rotation for d in ds]
    if len(rotation_darts)!=len(set(rotation_darts)):
        errors.append("a dart occurs more than once in the rotation system")
    if set(rotation_darts)!=set(edge_map):
        errors.append("rotation system must contain every paired dart exactly once")
    if errors:
        return errors
    rot=dict(cert.rotation)
    darts=set(edge_map)
    if len(rot)!=len(cert.rotation):
        errors.append("rotation system repeats a vertex")
    for c in (a,b):
        if (not isinstance(c.cyclic_darts, tuple)
                or len(c.cyclic_darts)!=4
                or not all(isinstance(d, str) and d.strip() for d in c.cyclic_darts)):
            errors.append(f"{c.vertex}: cyclic_darts must contain four non-empty string IDs")
            continue
        if (not isinstance(c.strand_by_dart, tuple)
                or len(c.strand_by_dart)!=4
                or not all(isinstance(s, str) and s.strip() for s in c.strand_by_dart)):
            errors.append(f"{c.vertex}: strand_by_dart must contain four non-empty string labels")
            continue
        rotation_order = rot.get(c.vertex, ())
        if len(set(c.cyclic_darts)) != 4 or set(c.cyclic_darts) != set(rotation_order):
            errors.append(f"{c.vertex}: rotation must list its four distinct incident darts")
        elif not any(
            c.cyclic_darts == rotation_order[i:] + rotation_order[:i]
            for i in range(4)
        ):
            errors.append(
                f"{c.vertex}: cyclic_darts order must agree with the rotation system "
                "up to cyclic shift"
            )
        if not (c.strand_by_dart[0]==c.strand_by_dart[2]
                and c.strand_by_dart[1]==c.strand_by_dart[3]
                and c.strand_by_dart[0]!=c.strand_by_dart[1]):
            errors.append(f"{c.vertex}: opposite darts must define two distinct strands")
        if not isinstance(c.over_strand, str) or c.over_strand not in c.strand_by_dart:
            errors.append(f"{c.vertex}: over-strand is not incident")
        if type(c.sign) is not int or c.sign not in (-1,1):
            errors.append(f"{c.vertex}: crossing sign must be integer +1 or -1")
    if errors: return errors
    # The two sides of the candidate bigon must be two distinct edges joining A to B.
    incident_a=[d for d in a.cyclic_darts if edge_map.get(d) in b.cyclic_darts]
    incident_b=[d for d in b.cyclic_darts if edge_map.get(d) in a.cyclic_darts]
    if len(incident_a)!=2 or len(incident_b)!=2:
        return ["bigon boundary must consist of exactly two edges joining the crossings"]
    if len({edge_map[d] for d in incident_a})!=2:
        errors.append("bigon boundary edges are not distinct")
    # Each side must follow a strand, and the two sides must be different strands.
    strands_a={a.strand_by_dart[a.cyclic_darts.index(d)] for d in incident_a}
    strands_b={b.strand_by_dart[b.cyclic_darts.index(edge_map[d])] for d in incident_a}
    if len(strands_a)!=2 or len(strands_b)!=2:
        errors.append("bigon sides must belong to two distinct strands")
    for d in incident_a:
        da=edge_map[d]
        sa=a.strand_by_dart[a.cyclic_darts.index(d)]
        sb=b.strand_by_dart[b.cyclic_darts.index(da)]
        if sa!=sb:
            errors.append("strand identity is not preserved along a bigon side")
    if a.sign != -b.sign:
        errors.append("oriented crossing signs are not opposite")
    if a.over_strand != b.over_strand:
        errors.append("the same strand is not over at both crossings")
    # Verify that the supplied rotation system has a face of length two
    # whose boundary uses precisely the two connecting edges.
    sigma={}
    vertex_by_dart={}
    for vertex,ds in cert.rotation:
        for i,d in enumerate(ds):
            if d in vertex_by_dart:
                errors.append(f"dart {d} occurs more than once in the rotation system")
            vertex_by_dart[d]=vertex
            sigma[d]=ds[(i-1)%len(ds)] if ds else d
    if set(sigma)!=darts:
        errors.append("rotation system does not cover every dart exactly once")
    if errors:
        return errors

    phi={d:sigma[edge_map[d]] for d in darts}
    faces=_cycles(phi)

    # Check planarity component by component. A disconnected map can have
    # total Euler characteristic 2 while one component is non-planar, so a
    # single global V-E+F check would be insufficient.
    adjacency={v:set() for v,_ in cert.rotation}
    for d,mate in edge_map.items():
        va,vb=vertex_by_dart[d],vertex_by_dart[mate]
        adjacency[va].add(vb)
        adjacency[vb].add(va)
    component_of={}
    components=[]
    for vertex in adjacency:
        if vertex in component_of:
            continue
        cid=len(components)
        stack=[vertex]; members=set()
        while stack:
            current=stack.pop()
            if current in members:
                continue
            members.add(current); component_of[current]=cid
            stack.extend(adjacency[current]-members)
        components.append(members)
    for cid,members in enumerate(components):
        vertex_count=len(members)
        edge_count=sum(1 for d,mate in edge_map.items()
                       if vertex_by_dart[d] in members and d < mate)
        face_count=sum(1 for face in faces
                       if face and vertex_by_dart[face[0]] in members)
        if vertex_count-edge_count+face_count != 2:
            errors.append(
                f"rotation component {cid} is not a planar sphere embedding "
                f"(V-E+F={vertex_count-edge_count+face_count}, expected 2)"
            )

    # A length-two face elsewhere in the map is irrelevant: its two
    # boundary darts must be exactly the candidate A/B crossings, and
    # each dart must run along one of the two A--B connecting edges.
    bigon_faces=[
        face for face in faces
        if len(face)==2
        and {vertex_by_dart.get(d) for d in face}=={a.vertex,b.vertex}
        and all(
            (vertex_by_dart.get(d)==a.vertex and edge_map[d] in b.cyclic_darts)
            or (vertex_by_dart.get(d)==b.vertex and edge_map[d] in a.cyclic_darts)
            for d in face
        )
    ]
    if not bigon_faces:
        errors.append("rotation system contains no two-edge bigon face for the candidate crossings")
    return errors

def require_valid_bigon(cert: BigonCertificate) -> None:
    errors=validate_bigon(cert)
    if errors: raise ValueError("; ".join(errors))
