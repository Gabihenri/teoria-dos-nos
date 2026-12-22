"""Global pairwise intersection audit for both geometric joins P*C.

This combines nondegeneracy and conservative pair classification. A positive
result certifies every tetrahedron pair; unresolved pairs remain explicit.
"""
from __future__ import annotations
from dataclasses import dataclass
from scripts.verify_join_ball_geometric_anchors import (
    JoinBallGeometricAnchorCertificate, audit_join_ball_geometric_anchors,
)
from scripts.verify_join_ball_tetrahedra import audit_join_ball_tetrahedra
from scripts.audit_join_tetrahedron_lower_dimensional_pairs import (
    audit_lower_dimensional_tetrahedron_pairs,
)

@dataclass(frozen=True)
class JoinBallGlobalIntersectionAudit:
    errors: tuple[str, ...]
    source_pairs_checked: int
    target_pairs_checked: int
    source_edge_pairs_certified: int
    target_edge_pairs_certified: int
    source_vertex_pairs_certified: int
    target_vertex_pairs_certified: int
    source_disjoint_pairs_certified: int
    target_disjoint_pairs_certified: int
    source_inconclusive_pairs: int
    target_inconclusive_pairs: int
    source_nondegenerate: bool
    target_nondegenerate: bool

    @property
    def certified_global_geometric_complexes(self) -> bool:
        return (not self.errors and self.source_nondegenerate and self.target_nondegenerate
                and self.source_inconclusive_pairs==0 and self.target_inconclusive_pairs==0)

def _build(path, circle, coordinates):
    points=dict(zip(path,coordinates))
    points.update({v:p for v,p in zip(circle,coordinates[len(path):])})
    tetrahedra=tuple((a,b,circle[j],circle[(j+1)%3])
                     for a,b in zip(path,path[1:]) for j in range(3))
    return tetrahedra,points

def audit_join_ball_global_intersections(
    cert: JoinBallGeometricAnchorCertificate,
) -> JoinBallGlobalIntersectionAudit:
    anchors=audit_join_ball_geometric_anchors(cert)
    if not anchors.certified_anchor_compatibility:
        return JoinBallGlobalIntersectionAudit(("geometric anchor compatibility is invalid",),
            0,0,0,0,0,0,0,0,0,0,False,False)
    volume=audit_join_ball_tetrahedra(cert)
    source_coords=cert.source_path_points+cert.circle_points
    target_coords=cert.target_path_points+cert.circle_points
    st,sp=_build(cert.combinatorial.source_path,cert.combinatorial.circle_vertices,source_coords)
    tt,tp=_build(cert.combinatorial.target_path,cert.combinatorial.circle_vertices,target_coords)
    sa=audit_lower_dimensional_tetrahedron_pairs(st,sp)
    ta=audit_lower_dimensional_tetrahedron_pairs(tt,tp)
    errors=[]
    if not volume.all_tetrahedra_nondegenerate:
        errors.extend(volume.errors)
    if sa.inconclusive_pairs: errors.append("source complex has unresolved tetrahedron pairs")
    if ta.inconclusive_pairs: errors.append("target complex has unresolved tetrahedron pairs")
    return JoinBallGlobalIntersectionAudit(tuple(errors),sa.pairs_checked,ta.pairs_checked,
        sa.edge_pairs_certified,ta.edge_pairs_certified,
        sa.vertex_pairs_certified,ta.vertex_pairs_certified,
        sa.disjoint_pairs_certified,ta.disjoint_pairs_certified,
        sa.inconclusive_pairs,ta.inconclusive_pairs,
        all(volume.source_signed_determinants),all(volume.target_signed_determinants))
