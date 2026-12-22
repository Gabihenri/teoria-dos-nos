"""Exact convex homotopy between projection directions on overlapping arc charts."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias

Q: TypeAlias = Fraction
Vector3: TypeAlias = tuple[Q,Q,Q]

@dataclass(frozen=True)
class DirectionHomotopyAudit:
    errors: tuple[str,...]
    overlap_products_start: tuple[Q,...]
    overlap_products_end: tuple[Q,...]
    @property
    def certified(self)->bool:
        return not self.errors

def audit_projection_direction_homotopy(
    overlap_vectors: tuple[Vector3,...],
    direction_start: Vector3,
    direction_end: Vector3,
)->DirectionHomotopyAudit:
    errors=[]
    if not overlap_vectors:
        return DirectionHomotopyAudit(("overlap must contain at least one segment",),(),())
    for name,w in (("start",direction_start),("end",direction_end)):
        if len(w)!=3 or any(not isinstance(x,Fraction) for x in w):
            errors.append(f"{name} direction must be a rational 3-vector")
        elif w==(Q(0),Q(0),Q(0)):
            errors.append(f"{name} direction must be nonzero")
    if any(len(v)!=3 or any(not isinstance(x,Fraction) for x in v) for v in overlap_vectors):
        errors.append("overlap segment vectors must be rational 3-vectors")
    if errors:
        return DirectionHomotopyAudit(tuple(errors),(),())
    start=tuple(sum(direction_start[k]*v[k] for k in range(3)) for v in overlap_vectors)
    end=tuple(sum(direction_end[k]*v[k] for k in range(3)) for v in overlap_vectors)
    if any(x<=0 for x in start):
        errors.append("start direction is not positive on every overlap segment")
    if any(x<=0 for x in end):
        errors.append("end direction is not positive on every overlap segment")
    # For w(t)=(1-t)w0+t*w1, each dot product is affine in t.
    # Strict positivity at both endpoints implies strict positivity for all t in [0,1].
    return DirectionHomotopyAudit(tuple(errors),start,end)
