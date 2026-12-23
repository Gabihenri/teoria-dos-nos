"""Exact audit of orthogonal projections between adjacent normal planes."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias
from scripts.audit_r1_normal_frames import audit_r1_normal_frames, Vector3, _dot

Q=Fraction
Matrix2=tuple[tuple[Q,Q],tuple[Q,Q]]

@dataclass(frozen=True)
class NormalPlaneProjection:
    source_segment: int
    target_segment: int
    matrix: Matrix2
    determinant: Q
    tangent_dot: Q
    rank_two: bool
    orientation_preserving: bool

@dataclass(frozen=True)
class NormalPlaneProjectionAudit:
    errors: tuple[str,...]
    projections: tuple[NormalPlaneProjection,...]
    @property
    def certified(self)->bool:
        return not self.errors and bool(self.projections)

def audit_normal_plane_orthogonal_projections(vertices:tuple[Vector3,...])->NormalPlaneProjectionAudit:
    frame=audit_r1_normal_frames(vertices)
    if not frame.certified:
        return NormalPlaneProjectionAudit(tuple(frame.errors),())
    reports=[]
    for i in range(len(frame.tangents)-1):
        d=frame.tangents[i+1]
        dd=_dot(d,d)
        n0,m0=frame.first_normals[i],frame.second_normals[i]
        n1,m1=frame.first_normals[i+1],frame.second_normals[i+1]
        def project(v:Vector3)->Vector3:
            scale=_dot(v,d)/dd
            return tuple(v[k]-scale*d[k] for k in range(3))
        pn,pm=project(n0),project(m0)
        # The target normal frame is orthogonal: n1.m1=0.
        a=_dot(pn,n1)/_dot(n1,n1)
        c=_dot(pn,m1)/_dot(m1,m1)
        b=_dot(pm,n1)/_dot(n1,n1)
        e=_dot(pm,m1)/_dot(m1,m1)
        det=a*e-b*c
        tangent_dot=_dot(frame.tangents[i],d)
        reports.append(NormalPlaneProjection(
            i+1,i+2,((a,b),(c,e)),det,tangent_dot,det!=0,det>0
        ))
    return NormalPlaneProjectionAudit((),tuple(reports))
