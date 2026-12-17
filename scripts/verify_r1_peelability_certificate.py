#!/usr/bin/env python3
"""Validate a supplied ordered certificate of Reidemeister-I peelability.

This checks consistency of transcribed evidence. It does not infer monogons
from a planar diagram; disk/interior claims must be justified independently.
"""
from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class R1Removal:
    crossing_id: str
    monogon_arc_id: str
    boundary_intersections: int
    interior_crossings: tuple[str, ...]
    interior_arcs: tuple[str, ...]
    local_r1_move: bool
    outside_unchanged: bool
    orientation_preserved: bool

@dataclass(frozen=True)
class R1PeelabilityCertificate:
    diagram_id: str
    smoothed_crossing: str
    initial_crossings: tuple[str, ...]
    removals: tuple[R1Removal, ...]
    final_diagram_id: str
    target_diagram_id: str
    target_crossings: tuple[str, ...]
    boundary_signature: tuple[str, ...]

def validate_removal(removal: R1Removal) -> list[str]:
    errors: list[str] = []
    if not removal.crossing_id:
        errors.append("R1 removal crossing id must be nonempty")
    if not removal.monogon_arc_id:
        errors.append("monogon arc id must be nonempty")
    if removal.boundary_intersections != 2:
        errors.append("monogon disk boundary must meet the diagram in exactly two points")
    if removal.interior_crossings:
        errors.append("monogon disk contains crossings")
    if removal.interior_arcs:
        errors.append("monogon disk contains additional diagram arcs")
    if not removal.local_r1_move:
        errors.append("local Reidemeister-I move not certified")
    if not removal.outside_unchanged:
        errors.append("diagram outside the R1 disk is not certified unchanged")
    if not removal.orientation_preserved:
        errors.append("orientation is not certified as preserved")
    return errors

def validate_certificate(cert: R1PeelabilityCertificate) -> list[str]:
    errors: list[str] = []
    if not cert.diagram_id or not cert.final_diagram_id or not cert.target_diagram_id:
        errors.append("diagram identifiers must be nonempty")
    if not cert.smoothed_crossing:
        errors.append("smoothed crossing id must be nonempty")
    if len(set(cert.initial_crossings)) != len(cert.initial_crossings):
        errors.append("initial crossing ids must be unique")
    if cert.smoothed_crossing not in cert.initial_crossings:
        errors.append("smoothed crossing is absent from the initial diagram")
    if len(cert.boundary_signature) != 4 or len(set(cert.boundary_signature)) != 4:
        errors.append("relative boundary must have exactly four distinct ports")
    removed: set[str] = set()
    for i, step in enumerate(cert.removals, 1):
        errors.extend(f"step {i}: {e}" for e in validate_removal(step))
        if step.crossing_id == cert.smoothed_crossing:
            errors.append(f"step {i}: smoothed crossing cannot be removed by R1")
        if step.crossing_id not in cert.initial_crossings:
            errors.append(f"step {i}: crossing is absent from the initial diagram")
        if step.crossing_id in removed:
            errors.append(f"step {i}: crossing is removed more than once")
        removed.add(step.crossing_id)
    expected_final = set(cert.initial_crossings) - {cert.smoothed_crossing} - removed
    target = set(cert.target_crossings)
    if len(target) != len(cert.target_crossings):
        errors.append("target crossing ids must be unique")
    if expected_final != target:
        errors.append("final crossing set does not match the declared target diagram")
    if cert.final_diagram_id != cert.target_diagram_id:
        errors.append("final diagram is not identified with the target host smoothing")
    return errors

def require_valid_certificate(cert: R1PeelabilityCertificate) -> None:
    errors = validate_certificate(cert)
    if errors:
        raise ValueError("; ".join(errors))

if __name__ == "__main__":
    print("R1 peelability certificate checker ready; provide a certificate via the Python API.")
