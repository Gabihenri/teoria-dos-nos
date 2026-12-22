"""Conservative aggregate audit for a geometric join-ball realization."""
from __future__ import annotations
from dataclasses import dataclass
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate, audit_join_ball_geometric_anchors
from scripts.verify_join_ball_tetrahedra import audit_join_ball_tetrahedra
from scripts.audit_join_ball_pair_inventory import audit_join_ball_pair_inventory, summarize_join_ball_pair_inventory, audit_separation_witness_coverage
from scripts.audit_join_ball_global_orientation import audit_join_ball_global_orientation
from scripts.audit_join_ball_boundary_geometry import audit_join_ball_boundary_geometry
from scripts.audit_join_ball_shared_simplex_intersections import audit_shared_simplex_intersections
from scripts.audit_join_ball_triangulation_structure import audit_join_ball_triangulation_structure
from scripts.audit_join_ball_vertex_edge_links import audit_join_ball_vertex_edge_links

@dataclass(frozen=True)
class JoinBallGeometricRealizationAudit:
    errors: tuple[str,...]
    anchor_compatibility: bool
    tetrahedra_nondegenerate: bool
    all_pair_intersections_certified: bool
    global_orientation_coherent: bool
    boundary_geometrically_embedded: bool
    separation_witnesses_complete: bool
    shared_simplex_intersections_complete: bool
    triangulation_structure_valid: bool
    vertex_edge_links_valid: bool
    pair_summary: dict
    @property
    def certified_embedded_3ball(self) -> bool:
        return (not self.errors and self.anchor_compatibility and self.tetrahedra_nondegenerate
                and self.all_pair_intersections_certified and self.global_orientation_coherent
                and self.boundary_geometrically_embedded and self.separation_witnesses_complete and self.shared_simplex_intersections_complete and self.triangulation_structure_valid and self.vertex_edge_links_valid)

def audit_join_ball_geometric_realization(cert: JoinBallGeometricAnchorCertificate):
    anchors=audit_join_ball_geometric_anchors(cert)
    if not anchors.certified_anchor_compatibility:
        return JoinBallGeometricRealizationAudit(("invalid geometric anchors",),False,False,False,False,False,False,False,False,False,{})
    volume=audit_join_ball_tetrahedra(cert)
    pairs=audit_join_ball_pair_inventory(cert)
    orientation=audit_join_ball_global_orientation(cert)
    boundary=audit_join_ball_boundary_geometry(cert)
    witness_coverage=audit_separation_witness_coverage(cert)
    shared_intersections=audit_shared_simplex_intersections(cert)
    structure=audit_join_ball_triangulation_structure(cert.combinatorial.source_path,cert.combinatorial.circle_vertices)
    links=audit_join_ball_vertex_edge_links(cert.combinatorial.source_path,cert.combinatorial.circle_vertices)
    return JoinBallGeometricRealizationAudit(
        tuple(volume.errors)+tuple(pairs.errors)+tuple(orientation.errors)+tuple(boundary.errors)+tuple(witness_coverage.errors)+tuple(shared_intersections.errors)+tuple(structure.errors)+tuple(links.errors),
        anchors.certified_anchor_compatibility,
        volume.all_tetrahedra_nondegenerate,
        pairs.all_pairs_certified,
        orientation.coherent,
        boundary.both_boundaries_embedded,
        witness_coverage.complete,
        shared_intersections.complete,
        structure.structurally_valid,
        links.locally_manifold,
        summarize_join_ball_pair_inventory(pairs),
    )