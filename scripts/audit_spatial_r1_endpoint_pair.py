"""Paired endpoint audit for the spatial R1 patch configurations.

This checks that the before/after polygonal arcs are individually embedded
and share the same marked 3D endpoints. It deliberately does not certify
ambient isotopy between them.
"""
from __future__ import annotations
from dataclasses import dataclass
from scripts.verify_spatial_polygonal_embedding import (
    SpatialPolygonalLink, SpatialEmbeddingAudit, spatial_embedding_errors,
)

@dataclass(frozen=True)
class SpatialArcPairCertificate:
    before: tuple[tuple[tuple, ...], ...]
    after: tuple[tuple[tuple, ...], ...]

@dataclass(frozen=True)
class SpatialArcPairAudit:
    errors: tuple[str, ...]
    before_audit: SpatialEmbeddingAudit | None
    after_audit: SpatialEmbeddingAudit | None
    endpoints_match: bool

    @property
    def certified_pair_of_embeddings(self) -> bool:
        return (not self.errors and self.endpoints_match
                and self.before_audit is not None and self.before_audit.certified_embedding
                and self.after_audit is not None and self.after_audit.certified_embedding)

def audit_spatial_arc_pair(cert: SpatialArcPairCertificate) -> SpatialArcPairAudit:
    errors=[]
    if len(cert.before)!=1 or len(cert.after)!=1:
        return SpatialArcPairAudit(("exactly one before and one after arc are required",),None,None,False)
    before, after = cert.before[0], cert.after[0]
    if len(before)<2 or len(after)<2:
        return SpatialArcPairAudit(("both arcs need at least two vertices",),None,None,False)
    endpoints_match = before[0]==after[0] and before[-1]==after[-1]
    if not endpoints_match:
        errors.append("marked spatial endpoints differ")
    ba=spatial_embedding_errors(SpatialPolygonalLink((before,),(False,)))
    aa=spatial_embedding_errors(SpatialPolygonalLink((after,),(False,)))
    if not ba.certified_embedding:
        errors.append("before arc is not fully certified as an embedding")
    if not aa.certified_embedding:
        errors.append("after arc is not fully certified as an embedding")
    return SpatialArcPairAudit(tuple(errors),ba,aa,endpoints_match)
