"""Exact piecewise-linear projection monotonicity certificate for polygonal arcs."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias

Q: TypeAlias = Fraction
Vector3: TypeAlias = tuple[Q,Q,Q]

@dataclass(frozen=True)
class MonotoneBlock:
    first_segment: int
    last_segment: int
    direction: Vector3

@dataclass(frozen=True)
class PiecewiseMonotoneAudit:
    errors: tuple[str,...]
    blocks_checked: int
    segment_checks: int
    @property
    def certified(self) -> bool:
        return not self.errors

def audit_piecewise_monotone_arc(vertices: tuple[Vector3,...], blocks: tuple[MonotoneBlock,...]) -> PiecewiseMonotoneAudit:
    errors=[]
    if len(vertices)<2:
        return PiecewiseMonotoneAudit(("arc needs at least two vertices",),0,0)
    if any(len(p)!=3 or any(not isinstance(x,Fraction) for x in p) for p in vertices):
        return PiecewiseMonotoneAudit(("all vertices must have rational 3D coordinates",),0,0)
    n=len(vertices)-1
    expected=1
    checks=0
    for index,block in enumerate(blocks):
        if block.first_segment!=expected:
            errors.append(f"block {index}: blocks must form a consecutive partition without gaps or overlaps")
        if block.last_segment<block.first_segment or block.last_segment>n:
            errors.append(f"block {index}: invalid segment range")
            continue
        if len(block.direction)!=3 or any(not isinstance(x,Fraction) for x in block.direction):
            errors.append(f"block {index}: direction must be a rational 3-vector")
            continue
        if block.direction==(F(0),F(0),F(0)):
            errors.append(f"block {index}: direction must be nonzero")
            continue
        for j in range(block.first_segment-1,block.last_segment):
            delta=tuple(vertices[j+1][k]-vertices[j][k] for k in range(3))
            dot=sum(block.direction[k]*delta[k] for k in range(3))
            if dot<=0:
                errors.append(f"block {index}: segment {j+1} is not strictly increasing in the declared direction")
            checks+=1
        expected=block.last_segment+1
    if expected!=n+1:
        errors.append("blocks do not cover every segment")
    return PiecewiseMonotoneAudit(tuple(errors),len(blocks),checks)
