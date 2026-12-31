"""Exact composition of adjacent oriented normal-plane isomorphisms."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from scripts.audit_normal_plane_oblique_projections import (
    audit_normal_plane_oblique_projections, Matrix2, Q
)

@dataclass(frozen=True)
class GlobalNormalTransportAudit:
    errors: tuple[str,...]
    local_determinants: tuple[Q,...]
    composite_matrix: Matrix2 | None
    composite_determinant: Q | None
    @property
    def certified(self)->bool:
        return not self.errors and self.composite_matrix is not None and self.composite_determinant is not None and self.composite_determinant>0

def _multiply(a:Matrix2,b:Matrix2)->Matrix2:
    return tuple(
        tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )

def audit_global_normal_plane_transport(vertices,directions)->GlobalNormalTransportAudit:
    local=audit_normal_plane_oblique_projections(vertices,directions)
    if not local.certified:
        return GlobalNormalTransportAudit(tuple(local.errors),(),None,None)
    identity:Matrix2=((Q(1),Q(0)),(Q(0),Q(1)))
    composite=identity
    for item in local.projections:
        composite=_multiply(item.matrix,composite)
    det=composite[0][0]*composite[1][1]-composite[0][1]*composite[1][0]
    product=Q(1)
    for item in local.projections:
        product*=item.determinant
    errors=[]
    if det!=product:
        errors.append("composite determinant does not equal the product of local determinants")
    if det<=0:
        errors.append("composite transport does not preserve orientation")
    return GlobalNormalTransportAudit(tuple(errors),tuple(x.determinant for x in local.projections),composite,det)
