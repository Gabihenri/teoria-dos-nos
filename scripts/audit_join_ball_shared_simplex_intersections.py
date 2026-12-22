"""Audit exact intersection certificates for tetrahedra sharing a simplex."""
from __future__ import annotations
from dataclasses import dataclass
from scripts.audit_join_ball_pair_inventory import audit_join_ball_pair_inventory
from scripts.verify_join_ball_geometric_anchors import audit_join_ball_geometric_anchors

@dataclass(frozen=True)
class SharedSimplexIntersectionAudit:
    errors: tuple[str,...]
    checked_by_kind: tuple[tuple[str,int],...]
    @property
    def complete(self):
        return not self.errors

def audit_shared_simplex_intersections(cert):
    anchors=audit_join_ball_geometric_anchors(cert)
    if not anchors.certified_anchor_compatibility:
        return SharedSimplexIntersectionAudit(("invalid geometric anchors",),())
    report=audit_join_ball_pair_inventory(cert)
    errors=list(report.errors)
    checked={"face":0,"edge":0,"vertex":0}
    c=cert.combinatorial
    path_points={"source":dict(zip(c.source_path,cert.source_path_points)),
                 "target":dict(zip(c.target_path,cert.target_path_points))}
    for side,inventory in (("source",report.source),("target",report.target)):
        points=dict(path_points[side]); points.update(dict(zip(c.circle_vertices,cert.circle_points)))
        for record in inventory.records:
            if record.kind not in checked:
                continue
            expected=tuple(sorted(points[v] for v in record.shared))
            actual=tuple(sorted(record.intersection_vertices))
            if not record.certified:
                errors.append(f"{side}: shared-{record.kind} pair {record.left}/{record.right} is not certified: {record.reason}")
                continue
            if not actual:
                errors.append(f"{side}: shared-{record.kind} pair has no enumerated intersection vertices")
                continue
            if actual!=expected:
                errors.append(f"{side}: shared-{record.kind} pair intersection vertices do not equal the shared simplex vertices")
                continue
            checked[record.kind]+=1
    return SharedSimplexIntersectionAudit(tuple(errors),tuple((k,checked[k]) for k in ("face","edge","vertex")))