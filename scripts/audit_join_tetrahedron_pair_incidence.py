"""Conservative pairwise incidence audit for geometric join tetrahedra.

Pairs sharing a triangular face are certified to meet exactly in that face
only when their opposite vertices lie strictly on opposite sides of its plane.
Pairs sharing fewer vertices remain inconclusive; no global embedding claim
is made.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from scripts.verify_join_ball_geometric_anchors import (
    JoinBallGeometricAnchorCertificate, audit_join_ball_geometric_anchors,
)
from scripts.verify_join_ball_tetrahedra import _det, _sub

@dataclass(frozen=True)
class TetrahedronPairAudit:
    errors: tuple[str, ...]
    pairs_checked: int
    shared_face_pairs: int
    certified_face_intersections: int
    inconclusive_pairs: int
    same_side_face_pairs: int

    @property
    def all_pair_intersections_certified(self) -> bool:
        return not self.errors and self.inconclusive_pairs == 0 and self.same_side_face_pairs == 0

def _tetrahedra(path, circle):
    result=[]
    for a,b in zip(path,path[1:]):
        for j in range(3):
            result.append((a,b,circle[j],circle[(j+1)%3]))
    return tuple(result)

def _audit(points, path, circle):
    tets=_tetrahedra(path,circle)
    shared=certified=inconclusive=same=0
    errors=[]
    for left,right in combinations(tets,2):
        common=tuple(v for v in left if v in right)
        if len(common)==3:
            shared+=1
            opposite_left=next(v for v in left if v not in common)
            opposite_right=next(v for v in right if v not in common)
            a,b,c=(points[v] for v in common)
            side_l=_det(_sub(points[opposite_left],a),_sub(b,a),_sub(c,a))
            side_r=_det(_sub(points[opposite_right],a),_sub(b,a),_sub(c,a))
            if side_l*side_r<0:
                certified+=1
            elif side_l*side_r>0:
                same+=1
                errors.append("tetrahedra sharing a face lie on the same side")
            else:
                inconclusive+=1
                errors.append("shared-face pair has a degenerate opposite-side test")
        else:
            inconclusive+=1
    return errors,len(tuple(combinations(tets,2))),shared,certified,inconclusive,same

def audit_join_tetrahedron_pairs(
    cert: JoinBallGeometricAnchorCertificate,
) -> TetrahedronPairAudit:
    anchors=audit_join_ball_geometric_anchors(cert)
    if not anchors.certified_anchor_compatibility:
        return TetrahedronPairAudit(("geometric anchor compatibility is invalid",),0,0,0,0,0)
    source_points=dict(zip(cert.combinatorial.source_path,cert.source_path_points))
    source_points.update(zip(cert.combinatorial.circle_vertices,cert.circle_points))
    target_points=dict(zip(cert.combinatorial.target_path,cert.target_path_points))
    target_points.update(zip(cert.combinatorial.circle_vertices,cert.circle_points))
    totals=[0,0,0,0,0,0]
    for points,path in ((source_points,cert.combinatorial.source_path),
                        (target_points,cert.combinatorial.target_path)):
        result=_audit(points,path,cert.combinatorial.circle_vertices)
        totals=[a+b for a,b in zip(totals,result[1:])]
    errors=[]
    if totals[4]:
        errors.append(f"{totals[4]} tetrahedron pairs remain inconclusive")
    if totals[5]:
        errors.append(f"{totals[5]} shared-face pairs overlap on the same side")
    return TetrahedronPairAudit(tuple(errors),totals[0],totals[1],totals[2],totals[3],totals[4]+totals[5])
