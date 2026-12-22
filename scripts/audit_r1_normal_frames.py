"""Exact oriented normal-plane frames along a rational spatial polygonal arc."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias

Q: TypeAlias = Fraction
Vector3: TypeAlias = tuple[Q,Q,Q]

@dataclass(frozen=True)
class NormalFrameAudit:
    errors: tuple[str,...]
    tangents: tuple[Vector3,...]
    first_normals: tuple[Vector3,...]
    second_normals: tuple[Vector3,...]
    tangent_first_dots: tuple[Q,...]
    tangent_second_dots: tuple[Q,...]
    orientation_determinants: tuple[Q,...]
    adjacent_first_normal_dots: tuple[Q,...]
    @property
    def certified(self)->bool:
        return not self.errors and bool(self.tangents)

def _dot(a:Vector3,b:Vector3)->Q:
    return sum(a[i]*b[i] for i in range(3))

def _cross(a:Vector3,b:Vector3)->Vector3:
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

def audit_r1_normal_frames(vertices:tuple[Vector3,...],reference:Vector3=(Q(0),Q(0),Q(1)))->NormalFrameAudit:
    errors=[]
    if len(vertices)<2:
        return NormalFrameAudit(("at least two vertices are required",),(),(),(),(),(),(),())
    if any(len(p)!=3 or any(not isinstance(x,Fraction) for x in p) for p in vertices):
        return NormalFrameAudit(("vertices must have rational coordinates",),(),(),(),(),(),(),())
    if len(reference)!=3 or any(not isinstance(x,Fraction) for x in reference) or reference==(Q(0),Q(0),Q(0)):
        return NormalFrameAudit(("reference must be a nonzero rational 3-vector",),(),(),(),(),(),(),())
    tangents=[]; first=[]; second=[]; td1=[]; td2=[]; dets=[]
    for i in range(len(vertices)-1):
        d=tuple(vertices[i+1][k]-vertices[i][k] for k in range(3))
        dd=_dot(d,d)
        if dd==0:
            errors.append(f"segment {i+1} is degenerate")
            continue
        n=tuple(reference[k]-_dot(reference,d)/dd*d[k] for k in range(3))
        if _dot(n,n)==0:
            errors.append(f"reference is parallel to segment {i+1}")
            continue
        m=_cross(d,n)
        tangents.append(d); first.append(n); second.append(m)
        td1.append(_dot(d,n)); td2.append(_dot(d,m))
        dets.append(_dot(d,_cross(n,m)))
    adjacent=tuple(_dot(first[i],first[i+1]) for i in range(len(first)-1))
    if any(x!=0 for x in td1+td2):
        errors.append("normal frame vectors are not perpendicular to tangent")
    if any(x<=0 for x in dets):
        errors.append("normal frame is degenerate or has incorrect orientation")
    if any(x<=0 for x in adjacent):
        errors.append("first normal directions are not positively compatible at a vertex")
    return NormalFrameAudit(tuple(errors),tuple(tangents),tuple(first),tuple(second),tuple(td1),tuple(td2),tuple(dets),adjacent)
