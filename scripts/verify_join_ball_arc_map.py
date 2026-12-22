"""Combinatorial PL 3-ball model: interval join a triangulated circle.

The join of a path interval P with a 3-cycle C is a triangulated 3-ball.
Its boundary is the suspension of C over the two endpoints of P.
A simplicial isomorphism fixing those boundary vertices pointwise is a
combinatorial PL homeomorphism relative to the boundary. This module does
not certify a geometric realization of a particular spatial arc in R^3.
"""
from __future__ import annotations
from dataclasses import dataclass
from itertools import combinations

@dataclass(frozen=True)
class JoinBallMapCertificate:
    source_path: tuple[int, ...]
    target_path: tuple[int, ...]
    circle_vertices: tuple[int, int, int]
    vertex_map: tuple[int, ...]

@dataclass(frozen=True)
class JoinBallMapAudit:
    errors: tuple[str, ...]
    tetrahedra_checked: int
    boundary_vertices_fixed: int
    path_edges_checked: int

    @property
    def certified_combinatorial_pl_homeomorphism(self) -> bool:
        return not self.errors

def _facets(path, circle):
    edges=tuple(zip(path,path[1:]))
    circle_edges=((circle[0],circle[1]),(circle[1],circle[2]),(circle[2],circle[0]))
    return {
        frozenset((a,b,c,d))
        for a,b in edges for c,d in circle_edges
    }

def audit_join_ball_map(cert: JoinBallMapCertificate) -> JoinBallMapAudit:
    errors=[]
    if len(cert.source_path)<2 or len(cert.target_path)<2:
        return JoinBallMapAudit(("both paths need at least two vertices",),0,0,0)
    if len(cert.source_path)!=len(cert.target_path):
        errors.append("source and target paths must have equal vertex counts")
    if len(set(cert.source_path))!=len(cert.source_path) or len(set(cert.target_path))!=len(cert.target_path):
        errors.append("path vertices must be distinct")
    if len(set(cert.circle_vertices))!=3:
        errors.append("circle must have three distinct vertices")
    all_source=cert.source_path+cert.circle_vertices
    all_target=cert.target_path+cert.circle_vertices
    if len(set(all_source))!=len(all_source) or len(set(all_target))!=len(all_target):
        errors.append("path and circle vertex labels must be disjoint")
    if len(cert.vertex_map)!=len(all_source) or set(cert.vertex_map)!=set(all_target):
        errors.append("vertex map must be a bijection on the join vertices")
    if errors:
        return JoinBallMapAudit(tuple(errors),0,0,0)
    mapping=dict(zip(all_source,cert.vertex_map))
    if tuple(mapping[v] for v in cert.source_path)!=cert.target_path:
        errors.append("simplicial map does not carry source path to target path in order")
    if tuple(mapping[v] for v in cert.circle_vertices)!=cert.circle_vertices:
        errors.append("circle boundary vertices are not fixed")
    boundary=(cert.source_path[0],cert.source_path[-1])+cert.circle_vertices
    fixed=sum(mapping[v]==v for v in boundary)
    if fixed!=len(boundary):
        errors.append("boundary vertices are not all fixed pointwise")
    source_facets=_facets(cert.source_path,cert.circle_vertices)
    target_facets=_facets(cert.target_path,cert.circle_vertices)
    mapped_facets={frozenset(mapping[v] for v in facet) for facet in source_facets}
    if mapped_facets!=target_facets:
        errors.append("join tetrahedra are not mapped bijectively")
    edge_checks=0
    for a,b in zip(cert.source_path,cert.source_path[1:]):
        if mapping[a] in cert.target_path and mapping[b] in cert.target_path:
            edge_checks+=1
    return JoinBallMapAudit(tuple(errors),len(mapped_facets),fixed,edge_checks)
