"""Exact lift of a certified planar R1 diagram to a spatial PL polygonal arc.

This checks strict height separation at the projected crossing. It does not
claim that the complete spatial arcs are embeddings or ambient isotopic.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from scripts.verify_reidemeister_r1_geometry import (
    R1DiskCertificate, r1_disk_certificate_errors, _self_intersections,
)

Q = Fraction

@dataclass(frozen=True)
class R1SpatialLiftCertificate:
    diagram: R1DiskCertificate
    before_heights: tuple[Q, ...]
    after_heights: tuple[Q, ...]

@dataclass(frozen=True)
class R1SpatialLiftAudit:
    errors: tuple[str, ...]
    crossing_point: tuple[Q, Q] | None
    over_height: Q | None
    under_height: Q | None

    @property
    def certified_crossing_lift(self) -> bool:
        return not self.errors

def audit_r1_spatial_lift(cert: R1SpatialLiftCertificate) -> R1SpatialLiftAudit:
    errors = list(r1_disk_certificate_errors(cert.diagram))
    before, after = cert.diagram.before_path, cert.diagram.after_path
    if len(cert.before_heights) != len(before):
        errors.append("before height count must match before path vertices")
    if len(cert.after_heights) != len(after):
        errors.append("after height count must match after path vertices")
    if errors:
        return R1SpatialLiftAudit(tuple(errors), None, None, None)
    if any(not isinstance(z, Q) for z in cert.before_heights + cert.after_heights):
        errors.append("all heights must be exact Fractions")
    hits = _self_intersections(after)
    if not hits or len(hits) != 1:
        errors.append("diagram must contain exactly one proper projected crossing")
        return R1SpatialLiftAudit(tuple(errors), None, None, None)
    i, j, point = hits[0]
    over, under = (i, j) if cert.diagram.over_segment_index == i else (j, i)
    def parameter(a, b, p):
        dx, dy = b[0]-a[0], b[1]-a[1]
        if dx:
            return (p[0]-a[0])/dx
        return (p[1]-a[1])/dy
    def height(segment):
        t = parameter(after[segment], after[segment+1], point)
        return cert.after_heights[segment] + t*(cert.after_heights[segment+1]-cert.after_heights[segment])
    over_z, under_z = height(over), height(under)
    if over_z <= under_z:
        errors.append("declared over branch must have strictly greater height at projected crossing")
    return R1SpatialLiftAudit(tuple(errors), point, over_z, under_z)
