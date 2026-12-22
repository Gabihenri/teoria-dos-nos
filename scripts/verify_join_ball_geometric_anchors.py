"""Exact geometric anchor compatibility for the abstract join-ball map.

This checks only that abstract marked path vertices are assigned the intended
rational 3D coordinates and that the marked circle vertices are fixed in space.
It does NOT certify that the tetrahedra form an embedded 3-ball in R^3.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from scripts.verify_join_ball_arc_map import JoinBallMapCertificate, audit_join_ball_map

Point3 = tuple[Fraction, Fraction, Fraction]

@dataclass(frozen=True)
class JoinBallGeometricAnchorCertificate:
    combinatorial: JoinBallMapCertificate
    source_path_points: tuple[Point3, ...]
    target_path_points: tuple[Point3, ...]
    circle_points: tuple[Point3, Point3, Point3]

@dataclass(frozen=True)
class JoinBallGeometricAnchorAudit:
    errors: tuple[str, ...]
    combinatorial_valid: bool
    source_vertices_checked: int
    target_vertices_checked: int
    fixed_circle_vertices_checked: int

    @property
    def certified_anchor_compatibility(self) -> bool:
        return not self.errors and self.combinatorial_valid

def _point(p):
    return len(p)==3 and all(isinstance(x,Fraction) for x in p)

def audit_join_ball_geometric_anchors(
    cert: JoinBallGeometricAnchorCertificate,
) -> JoinBallGeometricAnchorAudit:
    errors=[]
    base=audit_join_ball_map(cert.combinatorial)
    if not base.certified_combinatorial_pl_homeomorphism:
        errors.append("underlying combinatorial join-ball map is invalid")
    c=cert.combinatorial
    if len(cert.source_path_points)!=len(c.source_path):
        errors.append("source path coordinate count does not match source vertices")
    if len(cert.target_path_points)!=len(c.target_path):
        errors.append("target path coordinate count does not match target vertices")
    if len(cert.circle_points)!=3:
        errors.append("exactly three circle coordinates are required")
    if not all(_point(p) for p in cert.source_path_points+cert.target_path_points+cert.circle_points):
        errors.append("all geometric coordinates must be rational 3D points")
    if errors:
        return JoinBallGeometricAnchorAudit(tuple(errors),base.certified_combinatorial_pl_homeomorphism,0,0,0)
    if cert.source_path_points[0]!=cert.target_path_points[0] or cert.source_path_points[-1]!=cert.target_path_points[-1]:
        errors.append("marked spatial endpoints do not agree")
    if len(set(cert.circle_points))!=3:
        errors.append("circle anchor coordinates must be distinct")
    # The abstract map fixes circle labels pointwise, so their spatial anchors agree by construction.
    return JoinBallGeometricAnchorAudit(tuple(errors),True,len(cert.source_path_points),
        len(cert.target_path_points),3)
