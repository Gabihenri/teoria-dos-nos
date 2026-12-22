"""Exact global orientation compatibility audit for geometric join tetrahedra."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from scripts.audit_join_ball_pair_inventory import _build
from scripts.verify_join_ball_geometric_anchors import JoinBallGeometricAnchorCertificate, audit_join_ball_geometric_anchors
from scripts.verify_join_ball_tetrahedra import _det, _sub

@dataclass(frozen=True)
class ComplexOrientationAudit:
    tetrahedra_checked: int
    interior_faces_checked: int
    boundary_faces_checked: int
    invalid_incidence_faces: tuple[tuple[int,...], ...]
    orientation_conflicts: tuple[tuple[int,...], ...]
    degenerate_tetrahedra: tuple[tuple[int,...], ...]
    @property
    def coherent(self):
        return not self.invalid_incidence_faces and not self.orientation_conflicts and not self.degenerate_tetrahedra

@dataclass(frozen=True)
class JoinBallGlobalOrientationAudit:
    errors: tuple[str,...]
    source: ComplexOrientationAudit
    target: ComplexOrientationAudit
    @property
    def coherent(self):
        return not self.errors and self.source.coherent and self.target.coherent

def _parity_to_sorted(values):
    ordered=sorted(values)
    perm=[ordered.index(v) for v in values]
    inversions=sum(perm[i]>perm[j] for i in range(len(perm)) for j in range(i+1,len(perm)))
    return -1 if inversions%2 else 1

def _audit(tets,points):
    incidence={}
    degenerate=[]
    for tet in tets:
        a,b,c,d=(points[v] for v in tet)
        det=_det(_sub(b,a),_sub(c,a),_sub(d,a))
        if det==0: degenerate.append(tet); continue
        orientation=1 if det>0 else -1
        for i in range(4):
            face=tuple(tet[j] for j in range(4) if j!=i)
            key=tuple(sorted(face))
            induced=orientation*((-1)**i)*_parity_to_sorted(face)
            incidence.setdefault(key,[]).append(induced)
    invalid=tuple(face for face,signs in incidence.items() if len(signs)>2 or len(signs)==0)
    conflicts=tuple(face for face,signs in incidence.items() if len(signs)==2 and sum(signs)!=0)
    return ComplexOrientationAudit(len(tets),sum(len(x)==2 for x in incidence.values()),
        sum(len(x)==1 for x in incidence.values()),invalid,conflicts,tuple(degenerate))

def audit_join_ball_global_orientation(cert: JoinBallGeometricAnchorCertificate):
    anchors=audit_join_ball_geometric_anchors(cert)
    empty=ComplexOrientationAudit(0,0,0,(),(),())
    if not anchors.certified_anchor_compatibility:
        return JoinBallGlobalOrientationAudit(("invalid geometric anchors",),empty,empty)
    c=cert.combinatorial
    st,sp=_build(c.source_path,c.circle_vertices,cert.source_path_points,cert.circle_points)
    tt,tp=_build(c.target_path,c.circle_vertices,cert.target_path_points,cert.circle_points)
    return JoinBallGlobalOrientationAudit((),_audit(st,sp),_audit(tt,tp))