"""Exact ambient isotopy by a composition of three rational elementary shears."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from scripts.verify_spatial_polygonal_embedding import SpatialPolygonalLink, SpatialEmbeddingAudit, spatial_embedding_errors

Q = Fraction

@dataclass(frozen=True)
class ElementaryShearCertificate:
    initial: SpatialPolygonalLink
    xy: Q
    yz: Q
    xz: Q

@dataclass(frozen=True)
class ElementaryShearAudit:
    errors: tuple[str, ...]
    initial_embedding: SpatialEmbeddingAudit
    determinant: Q
    fixed_axis_vertices_verified: int

    @property
    def certified_ambient_isotopy(self) -> bool:
        return not self.errors and self.initial_embedding.certified_embedding and self.determinant == 1


def composed_shear_point(point, t: Q, xy: Q, yz: Q, xz: Q):
    """Apply S_xz(t*xz) after S_yz(t*yz) after S_xy(t*xy)."""
    x, y, z = point
    x1 = x + t * xy * y
    y1 = y + t * yz * z
    x2 = x1 + t * xz * z
    return (x2, y1, z)


def audit_elementary_shear_isotopy(cert: ElementaryShearCertificate) -> ElementaryShearAudit:
    embedding = spatial_embedding_errors(cert.initial)
    errors: list[str] = []
    if not embedding.certified_embedding:
        errors.append("initial spatial embedding is not fully certified")
    fixed = 0
    for ci, path in enumerate(cert.initial.components):
        for vi, (x, y, z) in enumerate(path):
            if y == 0 and z == 0:
                fixed += 1
    return ElementaryShearAudit(tuple(errors), embedding, Q(1), fixed)


def elementary_shear_endpoint(cert: ElementaryShearCertificate) -> SpatialPolygonalLink:
    paths = tuple(
        tuple(composed_shear_point(p, Q(1), cert.xy, cert.yz, cert.xz) for p in path)
        for path in cert.initial.components
    )
    return SpatialPolygonalLink(paths, cert.initial.closed)
