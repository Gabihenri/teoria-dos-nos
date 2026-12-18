"""Structural checks for local Reidemeister-patch certificates.

The checker verifies the interface contract and unchanged exterior data. It
does not prove that a local patch is geometrically embedded or is a genuine
R1/R2/R3 pattern; that requires explicit planar patch realizations.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PatchInterface:
    """Finite certificate data at the boundary of a proposed move disk.

    attachment_order is a marked, oriented cyclic word of strand-germ IDs.
    exterior_signature is a canonical, caller-supplied encoding of everything
    outside the move disk; it must be produced by a trusted diagram encoder.
    patch_crossings counts crossings strictly inside the disk.
    """
    attachment_order: tuple[str, ...]
    exterior_signature: tuple
    patch_crossings: int


@dataclass(frozen=True)
class ReidemeisterPatchCertificate:
    move_type: str
    before: PatchInterface
    after: PatchInterface


def patch_interface_errors(
    certificate: ReidemeisterPatchCertificate,
) -> list[str]:
    """Check necessary interface conditions; never certifies local geometry."""
    if certificate.move_type not in {"R1", "R2", "R3"}:
        return [f"unsupported Reidemeister move type: {certificate.move_type}"]

    before, after = certificate.before, certificate.after
    errors: list[str] = []
    for label, interface in (("before", before), ("after", after)):
        if len(interface.attachment_order) < 2:
            errors.append(f"{label}: move disk must have at least two attachments")
        if len(set(interface.attachment_order)) != len(interface.attachment_order):
            errors.append(f"{label}: attachment IDs must be distinct")
        if interface.patch_crossings < 0:
            errors.append(f"{label}: patch crossing count cannot be negative")
    if errors:
        return errors

    if before.attachment_order != after.attachment_order:
        errors.append("oriented cyclic attachment order differs")
    if before.exterior_signature != after.exterior_signature:
        errors.append("exterior diagram signature differs")

    delta = after.patch_crossings - before.patch_crossings
    allowed = {"R1": {-1, 1}, "R2": {-2, 2}, "R3": {0}}[certificate.move_type]
    if delta not in allowed:
        errors.append(
            f"{certificate.move_type} local crossing-count change must be "
            f"one of {sorted(allowed)}; got {delta}"
        )
    return errors
