"""Common audit interface for the exact local R1/R2/R3 geometry certificates.

The adapters preserve the native verifier as the authority for each move and
expose a normalized summary. A successful audit is a local polygonal diagram
certificate, not a general ambient-isotopy decision procedure.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from scripts.verify_reidemeister_r1_geometry import (
    R1DiskCertificate, r1_crossing_determinant_sign,
    r1_disk_certificate_errors, r1_disk_certificate_intersection,
)
from scripts.verify_reidemeister_r2_geometry import (
    R2DiskCertificate, r2_crossing_determinant_signs,
    r2_disk_certificate_crossings, r2_disk_certificate_errors,
)
from scripts.verify_reidemeister_r3_geometry import (
    R3BraidCertificate, r3_braid_certificate_errors,
    r3_crossing_data, r3_crossing_signs,
)


@dataclass(frozen=True)
class ReidemeisterGeometryAudit:
    move: str
    valid: bool
    errors: tuple[str, ...]
    crossing_count_before: int
    crossing_count_after: int
    crossing_keys: tuple[str, ...]
    signs_before: tuple[int, ...]
    signs_after: tuple[int, ...]
    over_data: tuple[tuple[str, str], ...]
    attachments_preserved: bool
    exterior_preserved: bool
    arithmetic: str = "exact rational coordinates"


def _r1(cert: R1DiskCertificate) -> ReidemeisterGeometryAudit:
    errors = tuple(r1_disk_certificate_errors(cert))
    sign = r1_crossing_determinant_sign(cert)
    valid_hit = r1_disk_certificate_intersection(cert) is not None
    return ReidemeisterGeometryAudit(
        move="R1", valid=not errors, errors=errors,
        crossing_count_before=0,
        crossing_count_after=1 if valid_hit else 0,
        crossing_keys=("self",) if valid_hit else (),
        signs_before=(), signs_after=(sign,) if sign in (-1, 1) else (),
        over_data=(("self", "segment"),) if valid_hit else (),
        attachments_preserved=(
            cert.before_path[:1] == cert.after_path[:1]
            and cert.before_path[-1:] == cert.after_path[-1:]
        ),
        exterior_preserved=cert.exterior_before == cert.exterior_after,
    )


def _r2(cert: R2DiskCertificate) -> ReidemeisterGeometryAudit:
    errors = tuple(r2_disk_certificate_errors(cert))
    crossings = r2_disk_certificate_crossings(cert)
    signs = r2_crossing_determinant_signs(cert)
    return ReidemeisterGeometryAudit(
        move="R2", valid=not errors, errors=errors,
        crossing_count_before=0,
        crossing_count_after=len(crossings),
        crossing_keys=tuple("P/Q" for _ in crossings),
        signs_before=(), signs_after=signs,
        over_data=(("P/Q", cert.over_strand),) if crossings else (),
        attachments_preserved=(
            cert.before_p[:1] == cert.after_p[:1]
            and cert.before_p[-1:] == cert.after_p[-1:]
            and cert.before_q[:1] == cert.after_q[:1]
            and cert.before_q[-1:] == cert.after_q[-1:]
        ),
        exterior_preserved=cert.exterior_before == cert.exterior_after,
    )


def _r3(cert: R3BraidCertificate) -> ReidemeisterGeometryAudit:
    errors = tuple(r3_braid_certificate_errors(cert))
    data = r3_crossing_data(cert)
    signs = r3_crossing_signs(cert)
    keys = ("AB", "AC", "BC")
    before = tuple(signs["before"][key] for key in keys)
    after = tuple(signs["after"][key] for key in keys)
    before_count = sum(data["before"][key] is not None for key in keys)
    after_count = sum(data["after"][key] is not None for key in keys)
    before_paths, after_paths = dict(cert.before), dict(cert.after)
    attachments = all(
        before_paths.get(name, ())[:1] == after_paths.get(name, ())[:1]
        and before_paths.get(name, ())[-1:] == after_paths.get(name, ())[-1:]
        for name in ("A", "B", "C")
    )
    over_map = {"/".join(pair): over for pair, over in cert.over_pairs}
    over_data = tuple((key, over_map.get(key)) for key in keys if key in over_map)
    return ReidemeisterGeometryAudit(
        move="R3", valid=not errors, errors=errors,
        crossing_count_before=before_count, crossing_count_after=after_count,
        crossing_keys=keys if after_count == 3 else tuple(
            key for key in keys if data["after"][key] is not None
        ),
        signs_before=tuple(value for value in before if value in (-1, 1)),
        signs_after=tuple(value for value in after if value in (-1, 1)),
        over_data=over_data, attachments_preserved=attachments,
        exterior_preserved=cert.exterior_before == cert.exterior_after,
    )


def audit_reidemeister_geometry(
    move: str, certificate: Any
) -> ReidemeisterGeometryAudit:
    """Audit one native R1, R2, or R3 certificate through a common interface."""
    normalized = move.upper()
    if normalized == "R1" and isinstance(certificate, R1DiskCertificate):
        return _r1(certificate)
    if normalized == "R2" and isinstance(certificate, R2DiskCertificate):
        return _r2(certificate)
    if normalized == "R3" and isinstance(certificate, R3BraidCertificate):
        return _r3(certificate)
    message = f"{normalized}: certificate type does not match requested move"
    return ReidemeisterGeometryAudit(
        move=normalized, valid=False, errors=(message,),
        crossing_count_before=0, crossing_count_after=0,
        crossing_keys=(), signs_before=(), signs_after=(), over_data=(),
        attachments_preserved=False, exterior_preserved=False,
    )
