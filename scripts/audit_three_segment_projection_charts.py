"""Exact rational projection charts covering every consecutive triple of arc segments."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias

Q: TypeAlias = Fraction
Vector3: TypeAlias = tuple[Q,Q,Q]

@dataclass(frozen=True)
class TripleChart:
    first_segment: int
    direction: Vector3

@dataclass(frozen=True)
class TripleProjectionAudit:
    errors: tuple[str,...]
    charts_checked: int
    segment_checks: int
    products: tuple[tuple[Q,...],...]
    @property
    def certified(self)->bool:
        return not self.errors and bool(self.products)

def audit_three_segment_projection_charts(
    vertices: tuple[Vector3,...], charts: tuple[TripleChart,...]
)->TripleProjectionAudit:
    errors=[]
    if len(vertices)<4:
        return TripleProjectionAudit(("arc needs at least three segments",),0,0,())
    if any(len(p)!=3 or any(not isinstance(x,Fraction) for x in p) for p in vertices):
        return TripleProjectionAudit(("vertices must have rational 3D coordinates",),0,0,())
    expected=len(vertices)-3
    if len(charts)!=expected:
        return TripleProjectionAudit((f"expected {expected} consecutive triple charts",),0,0,())
    all_products=[]
    for idx,chart in enumerate(charts):
        first=chart.first_segment
        if first!=idx+1:
            errors.append(f"chart {idx}: triple windows must be consecutive and ordered")
        if first<1 or first+2>len(vertices)-1:
            errors.append(f"chart {idx}: invalid triple segment range")
            continue
        w=chart.direction
        if len(w)!=3 or any(not isinstance(x,Fraction) for x in w):
            errors.append(f"chart {idx}: direction must be rational")
            continue
        if w==(Q(0),Q(0),Q(0)):
            errors.append(f"chart {idx}: direction must be nonzero")
            continue
        dots=[]
        for seg in range(first,first+3):
            delta=tuple(vertices[seg][k]-vertices[seg-1][k] for k in range(3))
            dots.append(sum(w[k]*delta[k] for k in range(3)))
        if any(x<=0 for x in dots):
            errors.append(f"chart {idx}: projection is not strictly increasing on all three segments")
        all_products.append(tuple(dots))
    return TripleProjectionAudit(tuple(errors),len(charts),sum(len(x) for x in all_products),tuple(all_products))
