"""Exact nondegeneracy audit for geometric tetrahedra of a join P*C.

This verifies that every tetrahedron has nonzero signed volume. It does not
verify pairwise intersection conditions or that the union is an embedded ball.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from scripts.verify_join_ball_geometric_anchors import (
    JoinBallGeometricAnchorCertificate, audit_join_ball_geometric_anchors,
)

Point3 = tuple[Fraction, Fraction, Fraction]

@dataclass(frozen=True)
class JoinBallTetrahedraAudit:
    errors: tuple[str, ...]
    source_tetrahedra_checked: int
    target_tetrahedra_checked: int
    source_signed_determinants: tuple[Fraction, ...]
    target_signed_determinants: tuple[Fraction, ...]

    @property
    def all_tetrahedra_nondegenerate(self) -> bool:
        return not self.errors and all(self.source_signed_determinants) and all(self.target_signed_determinants)

def _sub(a: Point3, b: Point3) -> Point3:
    return tuple(a[i]-b[i] for i in range(3))

def _det(a: Point3,b: Point3,c: Point3) -> Fraction:
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            -a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))

def _determinants(path: tuple[Point3,...], circle: tuple[Point3,Point3,Point3]):
    result=[]
    for a,b in zip(path,path[1:]):
        u=_sub(b,a)
        for j in range(3):
            c,d=circle[j],circle[(j+1)%3]
            result.append(_det(u,_sub(c,a),_sub(d,a)))
    return tuple(result)

def audit_join_ball_tetrahedra(
    cert: JoinBallGeometricAnchorCertificate,
) -> JoinBallTetrahedraAudit:
    anchors=audit_join_ball_geometric_anchors(cert)
    if not anchors.certified_anchor_compatibility:
        return JoinBallTetrahedraAudit(
            ("geometric anchor compatibility is invalid",),0,0,(),()
        )
    source=_determinants(cert.source_path_points,cert.circle_points)
    target=_determinants(cert.target_path_points,cert.circle_points)
    errors=[]
    if any(x==0 for x in source):
        errors.append("source join contains a degenerate tetrahedron")
    if any(x==0 for x in target):
        errors.append("target join contains a degenerate tetrahedron")
    return JoinBallTetrahedraAudit(tuple(errors),len(source),len(target),source,target)
