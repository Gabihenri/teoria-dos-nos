"""Full-path spatial embedding audit for the rational R1 lift."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from scripts.verify_r1_spatial_lift import R1SpatialLiftCertificate, audit_r1_spatial_lift
from scripts.verify_spatial_polygonal_embedding import (
    SpatialPolygonalLink, SpatialEmbeddingAudit, spatial_embedding_errors,
)

@dataclass(frozen=True)
class R1SpatialEmbeddingAudit:
    errors: tuple[str, ...]
    crossing_lift_valid: bool
    embedding_audit: SpatialEmbeddingAudit | None

    @property
    def certified_spatial_embedding(self) -> bool:
        return not self.errors and self.crossing_lift_valid and self.embedding_audit is not None and self.embedding_audit.certified_embedding

def audit_r1_spatial_embedding(cert: R1SpatialLiftCertificate) -> R1SpatialEmbeddingAudit:
    lift = audit_r1_spatial_lift(cert)
    if not lift.certified_crossing_lift:
        return R1SpatialEmbeddingAudit(tuple(lift.errors), False, None)
    path2 = cert.diagram.after_path
    path3 = tuple((p[0], p[1], z) for p,z in zip(path2,cert.after_heights))
    link = SpatialPolygonalLink((path3,), (False,))
    audit = spatial_embedding_errors(link)
    return R1SpatialEmbeddingAudit(audit.errors, True, audit)
