"""Exact certificate for a special ambient PL isotopy: a rational shear.

F_t(x,y,z)=(x+t*k*y,y,z), 0<=t<=1, is an ambient homeomorphism
for every t (determinant 1), and fixes the plane y=0 pointwise.
Polygonal links remain polygonal. The initial embedding is checked by the
conservative spatial verifier; the isotopy theorem then transports it.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from scripts.verify_spatial_polygonal_embedding import (
    SpatialPolygonalLink, SpatialEmbeddingAudit, spatial_embedding_errors,
)

Q = Fraction
VertexRef = tuple[int, int]


@dataclass(frozen=True)
class RationalShearIsotopyCertificate:
    initial: SpatialPolygonalLink
    shear: Q
    fixed_vertices: tuple[VertexRef, ...]


@dataclass(frozen=True)
class ShearIsotopyAudit:
    errors: tuple[str, ...]
    initial_embedding: SpatialEmbeddingAudit | None
    determinant: Q
    fixed_vertices_verified: int

    @property
    def certified_ambient_isotopy(self) -> bool:
        return not self.errors and self.initial_embedding is not None and self.initial_embedding.certified_embedding


def shear_point(point, parameter: Q, shear: Q):
    x, y, z = point
    return (x + parameter * shear * y, y, z)


def shear_isotopy_certificate_errors(
    cert: RationalShearIsotopyCertificate,
) -> ShearIsotopyAudit:
    errors: list[str] = []
    embedding = spatial_embedding_errors(cert.initial)
    if not embedding.certified_embedding:
        errors.append("initial spatial embedding is not fully certified")
    seen: set[VertexRef] = set()
    fixed_ok = 0
    for component_index, vertex_index in cert.fixed_vertices:
        ref = (component_index, vertex_index)
        if ref in seen:
            errors.append(f"duplicate fixed vertex reference {ref}")
            continue
        seen.add(ref)
        if not (0 <= component_index < len(cert.initial.components)):
            errors.append(f"fixed vertex component index out of range: {component_index}")
            continue
        path = cert.initial.components[component_index]
        if not (0 <= vertex_index < len(path)):
            errors.append(f"fixed vertex index out of range: {ref}")
            continue
        if path[vertex_index][1] != 0:
            errors.append(f"fixed vertex {ref} is not on the invariant plane y=0")
            continue
        fixed_ok += 1
    return ShearIsotopyAudit(tuple(errors), embedding, Q(1), fixed_ok)


def shear_isotopy_endpoint(
    cert: RationalShearIsotopyCertificate,
) -> SpatialPolygonalLink:
    """Return F_1 applied vertexwise; preserves component and vertex order."""
    transformed = tuple(
        tuple(shear_point(point, Q(1), cert.shear) for point in path)
        for path in cert.initial.components
    )
    return SpatialPolygonalLink(transformed, cert.initial.closed)
