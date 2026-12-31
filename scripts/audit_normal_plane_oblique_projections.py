"""Exact oblique projections between adjacent normal planes."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias
from scripts.audit_r1_normal_frames import audit_r1_normal_frames, Vector3, _dot

Q=Fraction
Matrix2=tuple[tuple[Q,Q],tuple[Q,Q]]

@dataclass(frozen=True)
class ObliqueNormalProjection:
    source_segment: int
    target_segment: int
    direction: Vector3
    source_direction_dot: Q
    target_direction_dot: Q
    matrix: Matrix2
    determinant: Q
    rank_two: bool
    orientation_preserving: bool

@dataclass(frozen=True)
class ObliqueNormalProjectionAudit:
    errors: tuple[str,...]
    projections: tuple[ObliqueNormalProjection,...]
    @property
    def certified(self)->bool:
        return not self.errors and bool(self.projections)

def audit_normal_plane_oblique_projections(
    vertices:tuple[Vector3,...],
    directions:tuple[Vector3,...],
)->ObliqueNormalProjectionAudit:
    frame=audit_r1_normal_frames(vertices)
    if not frame.certified:
        return ObliqueNormalProjectionAudit(tuple(frame.errors),())
    if len(directions)!=len(frame.tangents)-1:
        return ObliqueNormalProjectionAudit(("one oblique direction is required per adjacent segment pair",),())
    reports=[]
    for i,r in enumerate(directions):
        if len(r)!=3 or any(not isinstance(x,Fraction) for x in r):
            return ObliqueNormalProjectionAudit((f"direction {i+1} must be a rational 3-vector",),())
        if r==(Q(0),Q(0),Q(0)):
            return ObliqueNormalProjectionAudit((f"direction {i+1} must be nonzero",),())
        ds,dt=frame.tangents[i],frame.tangents[i+1]
        source_dot,target_dot=_dot(r,ds),_dot(r,dt)
        if source_dot==0:
            return ObliqueNormalProjectionAudit((f"direction {i+1} lies in the source normal plane; restriction is singular",),())
        if target_dot==0:
            return ObliqueNormalProjectionAudit((f"direction {i+1} is parallel to the target normal plane; projection is undefined",),())
        def project(v:Vector3)->Vector3:
            scale=_dot(v,dt)/target_dot
            return tuple(v[k]-scale*r[k] for k in range(3))
        ns,ms=frame.first_normals[i],frame.second_normals[i]
        nt,mt=frame.first_normals[i+1],frame.second_normals[i+1]
        pn,pm=project(ns),project(ms)
        a=_dot(pn,nt)/_dot(nt,nt)
        c=_dot(pn,mt)/_dot(mt,mt)
        b=_dot(pm,nt)/_dot(nt,nt)
        e=_dot(pm,mt)/_dot(mt,mt)
        det=a*e-b*c
        reports.append(ObliqueNormalProjection(
            i+1,i+2,r,source_dot,target_dot,((a,b),(c,e)),det,det!=0,det>0
        ))
    return ObliqueNormalProjectionAudit((),tuple(reports))
