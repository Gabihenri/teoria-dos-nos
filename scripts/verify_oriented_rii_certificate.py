#!/usr/bin/env python3
"""Validate the internal consistency of a *supplied* oriented RII certificate.

This checker does not infer planar geometry from a PDF/PD code. The booleans
"empty_bigon" and "boundary_preserved" are evidence fields supplied by a
separate diagram transcription and must be independently justified.
"""
from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class RIIpair:
    crossing_ids: tuple[str, str]
    strands: tuple[str, str]
    overstrand: str
    signs: tuple[int, int]
    empty_bigon: bool
    boundary_preserved: bool

@dataclass(frozen=True)
class ReducedState:
    state: str
    residual_crossing: str
    residual_strands: tuple[str, str]
    residual_sign: int
    boundary_signature: tuple[str, ...]
    pairs: tuple[RIIpair, ...]

def validate_pair(pair: RIIpair) -> list[str]:
    errors: list[str] = []
    if len(set(pair.crossing_ids)) != 2:
        errors.append("RII pair must contain two distinct crossings")
    if len(set(pair.strands)) != 2:
        errors.append("RII pair must use two distinct strands")
    if pair.overstrand not in pair.strands:
        errors.append("overstrand must be one of the participating strands")
    if pair.signs not in ((1, -1), (-1, 1)):
        errors.append("oriented crossing signs must be opposite")
    if not pair.empty_bigon:
        errors.append("empty bigon not certified")
    if not pair.boundary_preserved:
        errors.append("oriented boundary not certified as preserved")
    return errors

def validate_state(state: ReducedState) -> list[str]:
    """Check disjointness and boundary data inside one reduced state."""
    errors: list[str] = []
    if len(state.boundary_signature) != 4:
        errors.append("oriented boundary signature must contain four ports")
    if len(set(state.boundary_signature)) != len(state.boundary_signature):
        errors.append("oriented boundary ports must be distinct")
    if len(set(state.residual_strands)) != 2:
        errors.append("residual crossing must use two distinct strands")
    if state.residual_sign not in (-1, 1):
        errors.append("residual crossing sign must be +1 or -1")
    used_crossings: set[str] = set()
    for i, pair in enumerate(state.pairs, 1):
        for error in validate_pair(pair):
            errors.append(f"{state.state} pair {i}: {error}")
        overlap = used_crossings.intersection(pair.crossing_ids)
        if overlap:
            errors.append(f"{state.state} RII pairs reuse crossings: {sorted(overlap)}")
        used_crossings.update(pair.crossing_ids)
    if state.residual_crossing in used_crossings:
        errors.append(f"{state.state} residual crossing is also removed by RII")
    return errors

def validate_comparison(plus: ReducedState, minus: ReducedState) -> list[str]:
    errors: list[str] = []
    errors.extend(validate_state(plus))
    errors.extend(validate_state(minus))
    if plus.state != "Z+" or minus.state != "Z-":
        errors.append("states must be supplied in Z+, Z- order")
    if plus.boundary_signature != minus.boundary_signature:
        errors.append("oriented boundary signatures differ")
    if plus.residual_crossing != minus.residual_crossing:
        errors.append("residual crossing identity differs")
    if plus.residual_strands != minus.residual_strands:
        errors.append("residual strand pair differs")
    if plus.residual_sign != -minus.residual_sign:
        errors.append("residual crossing signs are not opposite")
    if len(plus.pairs) != len(minus.pairs):
        errors.append("different numbers of RII pairs")
    else:
        def key(p: RIIpair):
            return (p.crossing_ids, p.strands, p.overstrand)
        if {key(p) for p in plus.pairs} != {key(p) for p in minus.pairs}:
            errors.append("RII pairing is not identical between Z+ and Z-")
    return errors

def require_valid_comparison(plus: ReducedState, minus: ReducedState) -> None:
    errors = validate_comparison(plus, minus)
    if errors:
        raise ValueError("; ".join(errors))

if __name__ == "__main__":
    print("RII certificate consistency checker ready; provide certificates via the Python API.")
