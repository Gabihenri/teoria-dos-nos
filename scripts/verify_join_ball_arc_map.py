"""Combinatorial PL 3-ball model: interval join a triangulated circle.

The join of a path interval P with a 3-cycle C is a triangulated 3-ball.
The audit checks tetrahedral incidence and the exact boundary triangles,
as well as a simplicial map carrying the marked path and fixing the boundary.
It remains an abstract combinatorial certificate, not a geometric R1 model.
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
    boundary_triangles_checked: int = 0
    interior_triangles_checked: int = 0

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

def _face_incidence(tetrahedra):
    incidence={}
    for tet in tetrahedra:
        for face in combinations(tet,3):
            key=frozenset(face)
            incidence[key]=incidence.get(key,0)+1
    return incidence

def _boundary_triangles(path,circle):
    return {
        frozenset((endpoint,a,b))
        for endpoint in (path[0],path[-1])
        for a,b in ((circle[0],circle[1]),(circle[1],circle[2]),(circle[2],circle[0]))
    }

def _audit_ball_complex(path,circle,label):
    errors=[]
    tetrahedra=tuple(_facets(path,circle))
    if len(tetrahedra)!=(len(path)-1)*3:
        errors.append(f"{label}: duplicate or missing tetrahedra")
    incidence=_face_incidence(tetrahedra)
    expected=_boundary_triangles(path,circle)
    actual={face for face,count in incidence.items() if count==1}
    if actual!=expected:
        errors.append(f"{label}: boundary triangles do not equal the prescribed suspension")
    if any(count not in (1,2) for count in incidence.values()):
        errors.append(f"{label}: a triangular face has invalid incidence")
    if any(count==2 and face in expected for face,count in incidence.items()):
        errors.append(f"{label}: a prescribed boundary triangle is incident to two tetrahedra")
    if any(count==1 and face not in expected for face,count in incidence.items()):
        errors.append(f"{label}: an unexpected boundary triangle was found")
    return errors,tetrahedra,len(actual),sum(count==2 for count in incidence.values())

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
    source_errors,source_facets,source_boundary,source_interior=_audit_ball_complex(
        cert.source_path,cert.circle_vertices,"source"
    )
    target_errors,target_facets,target_boundary,target_interior=_audit_ball_complex(
        cert.target_path,cert.circle_vertices,"target"
    )
    errors.extend(source_errors+target_errors)
    mapped_facets={frozenset(mapping[v] for v in facet) for facet in source_facets}
    if mapped_facets!=set(target_facets):
        errors.append("join tetrahedra are not mapped bijectively")
    mapped_boundary={frozenset(mapping[v] for v in face)
                     for face in _boundary_triangles(cert.source_path,cert.circle_vertices)}
    if mapped_boundary!=_boundary_triangles(cert.target_path,cert.circle_vertices):
        errors.append("boundary triangles are not mapped bijectively")
    edge_checks=0
    for a,b in zip(cert.source_path,cert.source_path[1:]):
        if mapping[a] in cert.target_path and mapping[b] in cert.target_path:
            edge_checks+=1
    return JoinBallMapAudit(tuple(errors),len(mapped_facets),fixed,edge_checks,
                            min(source_boundary,target_boundary),
                            min(source_interior,target_interior))
