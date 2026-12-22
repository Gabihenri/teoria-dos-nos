"""Collect exact rational separating-normal certificates for join tetrahedron pairs."""
from __future__ import annotations
from dataclasses import dataclass
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate, audit_join_ball_geometric_anchors
from scripts.audit_join_tetrahedron_lower_dimensional_pairs import collect_feature_separation_certificates, FeatureSeparationCertificate

@dataclass(frozen=True)
class JoinBallFeatureCertificates:
    errors: tuple[str,...]
    source_certificates: tuple[FeatureSeparationCertificate,...]
    target_certificates: tuple[FeatureSeparationCertificate,...]

    @property
    def certificates_valid(self):
        return not self.errors and all(c.normal for c in self.source_certificates+self.target_certificates)

def _build(path,circle,path_points,circle_points):
    points=dict(zip(path,path_points)); points.update(zip(circle,circle_points))
    tetrahedra=tuple((a,b,circle[j],circle[(j+1)%3]) for a,b in zip(path,path[1:]) for j in range(3))
    return tetrahedra,points

def audit_join_ball_feature_certificates(cert):
    anchors=audit_join_ball_geometric_anchors(cert)
    if not anchors.certified_anchor_compatibility:
        return JoinBallFeatureCertificates(("invalid geometric anchors",),(),())
    c=cert.combinatorial
    st,sp=_build(c.source_path,c.circle_vertices,cert.source_path_points,cert.circle_points)
    tt,tp=_build(c.target_path,c.circle_vertices,cert.target_path_points,cert.circle_points)
    source=collect_feature_separation_certificates(st,sp)
    target=collect_feature_separation_certificates(tt,tp)
    return JoinBallFeatureCertificates((),source,target)
