"""Exact certificate for a shared local projection across adjacent monotone blocks."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias

Q: TypeAlias = Fraction
Vector3: TypeAlias = tuple[Q,Q,Q]

@dataclass(frozen=True)
class TransitionProjectionAudit:
    errors: tuple[str, ...]
    left_segment: int
    right_segment: int
    left_dot: Q | None
    right_dot: Q | None

    @property
    def certified(self) -> bool:
        return not self.errors

def audit_transition_projection(
    vertices: tuple[Vector3, ...],
    left_segment: int,
    right_segment: int,
    direction: Vector3,
) -> TransitionProjectionAudit:
    errors: list[str] = []
    if len(vertices) < 3:
        return TransitionProjectionAudit(("at least three vertices are required",),left_segment,right_segment,None,None)
    if any(len(p)!=3 or any(not isinstance(x,Fraction) for x in p) for p in vertices):
        return TransitionProjectionAudit(("vertices must have rational 3D coordinates",),left_segment,right_segment,None,None)
    if len(direction)!=3 or any(not isinstance(x,Fraction) for x in direction):
        return TransitionProjectionAudit(("direction must be a rational 3-vector",),left_segment,right_segment,None,None)
    if direction==(Q(0),Q(0),Q(0)):
        return TransitionProjectionAudit(("direction must be nonzero",),left_segment,right_segment,None,None)
    if right_segment!=left_segment+1:
        return TransitionProjectionAudit(("transition segments must be consecutive",),left_segment,right_segment,None,None)
    if left_segment<1 or right_segment>len(vertices)-1:
        return TransitionProjectionAudit(("transition segment indices are out of range",),left_segment,right_segment,None,None)
    deltas=[]
    for i in (left_segment,right_segment):
        deltas.append(tuple(vertices[i][k]-vertices[i-1][k] for k in range(3)))
    dots=tuple(sum(direction[k]*d[k] for k in range(3)) for d in deltas)
    if dots[0]<=0:
        errors.append("direction is not strictly increasing on the left block's terminal segment")
    if dots[1]<=0:
        errors.append("direction is not strictly increasing on the right block's initial segment")
    return TransitionProjectionAudit(tuple(errors),left_segment,right_segment,dots[0],dots[1])
