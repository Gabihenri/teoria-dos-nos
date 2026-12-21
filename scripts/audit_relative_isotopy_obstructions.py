"""Conservative relative-boundary obstruction audit for oriented tangles.

This module compares necessary invariants only. A successful report is
explicitly inconclusive: it is not an ambient-isotopy or Reidemeister proof.
"""
from __future__ import annotations
from dataclasses import dataclass
from scripts.verify_oriented_tangle_transcription import (
    OrientedTangle, boundary_connectivity_signature,
    boundary_orientation_signature, closed_component_count,
    combinatorial_isomorphic, relative_boundary_errors, validate_tangle,
)

@dataclass(frozen=True)
class RelativeIsotopyObstructionAudit:
    errors: tuple[str, ...]
    boundary_orientation_preserved: bool
    boundary_connectivity_preserved: bool
    closed_component_count_preserved: bool
    exact_diagram_encoding_isomorphic: bool
    conclusive_isotopy_certificate: bool = False

    @property
    def passes_necessary_conditions(self) -> bool:
        return not self.errors


def audit_relative_isotopy_obstructions(initial: OrientedTangle, final: OrientedTangle) -> RelativeIsotopyObstructionAudit:
    """Check necessary invariants without inferring isotopy from their match."""
    errors = []
    for label, tangle in (("initial", initial), ("final", final)):
        validation = validate_tangle(tangle)
        if validation:
            errors.append(f"{label} tangle is invalid: " + "; ".join(validation))
    if errors:
        return RelativeIsotopyObstructionAudit(tuple(errors), False, False, False, False)

    errors.extend(relative_boundary_errors(initial, final))
    orientation_ok = boundary_orientation_signature(initial) == boundary_orientation_signature(final)
    connectivity_ok = boundary_connectivity_signature(initial) == boundary_connectivity_signature(final)
    closed_ok = closed_component_count(initial) == closed_component_count(final)
    return RelativeIsotopyObstructionAudit(
        tuple(errors), orientation_ok, connectivity_ok, closed_ok,
        combinatorial_isomorphic(initial, final), False,
    )
