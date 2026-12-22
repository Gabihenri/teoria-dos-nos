"""Exact rational piecewise normal directions along the spatial R1 polygonal arc."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias

Q: TypeAlias = Fraction
Vector3: TypeAlias = tuple[Q,Q,Q]

@dataclass(frozen=True)
class PiecewiseNormalFieldAudit:
    errors: tuple[str,...]
    normals: tuple[Vector3,...]
    tangent_orthogonality: tuple[Q,...]
    squared_norms: tuple[Q,...]
    adjacent_dots: tuple[Q,...]
    @property
    def certified(self)->bool:
        return not self.errors

def _dot(a:Vector3,b:Vector3)->Q:
    return sum(x*y for x,y in zip(a,b))

def audit_piecewise_normal_field(
    vertices: tuple[Vector3,...],
    reference: Vector3=(Q(0),Q(0),Q(1)),
)->PiecewiseNormalFieldAudit:
    errors=[]
    if len(vertices)<2:
        return PiecewiseNormalFieldAudit(("at least two vertices are required",),(),(),(),())
    if any(len(p)!=3 or any(not isinstance(x,Fraction) for x in p) for p in vertices):
        return PiecewiseNormalFieldAudit(("vertices must have rational coordinates",),(),(),(),())
    if len(reference)!=3 or any(not isinstance(x,Fraction) for x in reference):
        return PiecewiseNormalFieldAudit(("reference vector must be rational",),(),(),(),())
    if reference==(Q(0),Q(0),Q(0)):
        return PiecewiseNormalFieldAudit(("reference vector must be nonzero",),(),(),(),())
    normals=[]; orth=[]; norms=[]
    for i in range(len(vertices)-1):
        tangent=tuple(vertices[i+1][k]-vertices[i][k] for k in range(3))
        tt=_dot(tangent,tangent)
        if tt==0:
            errors.append(f"segment {i+1} is degenerate")
            continue
        projection=_dot(reference,tangent)/tt
        normal=tuple(reference[k]-projection*tangent[k] for k in range(3))
        nn=_dot(normal,normal)
        if nn==0:
            errors.append(f"reference vector is parallel to segment {i+1}")
        normals.append(normal); orth.append(_dot(normal,tangent)); norms.append(nn)
    adjacent=tuple(_dot(normals[i],normals[i+1]) for i in range(len(normals)-1))
    if any(x!=0 for x in orth):
        errors.append("computed normal is not exactly orthogonal to its segment")
    if any(x<=0 for x in norms):
        errors.append("normal direction vanishes on a segment")
    if any(x<=0 for x in adjacent):
        errors.append("adjacent normal directions do not have positive dot product")
    return PiecewiseNormalFieldAudit(tuple(errors),tuple(normals),tuple(orth),tuple(norms),adjacent)
