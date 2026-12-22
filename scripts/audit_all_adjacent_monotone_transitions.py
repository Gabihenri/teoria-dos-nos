"""Audit a rational shared projection direction at every adjacent pair of arc segments."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from scripts.verify_monotone_block_transition import audit_transition_projection, TransitionProjectionAudit

Q=Fraction
Vector3=tuple[Q,Q,Q]

@dataclass(frozen=True)
class AdjacentTransitionsAudit:
    errors: tuple[str,...]
    transitions: tuple[TransitionProjectionAudit,...]
    @property
    def certified(self)->bool:
        return not self.errors and bool(self.transitions) and all(t.certified for t in self.transitions)

def audit_all_adjacent_transitions(vertices: tuple[Vector3,...], directions: tuple[Vector3,...])->AdjacentTransitionsAudit:
    errors=[]
    if len(vertices)<3:
        return AdjacentTransitionsAudit(("arc must have at least two segments",),())
    expected=len(vertices)-2
    if len(directions)!=expected:
        return AdjacentTransitionsAudit((f"expected {expected} transition directions",),())
    reports=tuple(
        audit_transition_projection(vertices,i,i+1,directions[i-1])
        for i in range(1,len(vertices)-1)
    )
    for i,report in enumerate(reports,1):
        errors.extend(f"transition {i}: {e}" for e in report.errors)
    return AdjacentTransitionsAudit(tuple(errors),reports)
