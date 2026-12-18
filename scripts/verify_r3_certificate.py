#!/usr/bin/env python3
"""Structural checks for a proposed local Reidemeister-III certificate.

This is a data-consistency checker, not a diagram recognizer or a proof that
an input transcription matches a published figure. It checks the three
pairwise crossings, a coherent over/under order, oriented boundary ports,
and before/after correspondence. Geometric support and the actual R3 movie
must still be justified independently.
"""
from __future__ import annotations
from dataclasses import dataclass
from itertools import combinations

@dataclass(frozen=True)
class Port:
    id: str
    strand: str
    direction: int  # +1 or -1 relative to the chosen boundary convention

@dataclass(frozen=True)
class Crossing:
    id: str
    strands: tuple[str, str]
    over: str
    sign: int

@dataclass(frozen=True)
class State:
    ports: tuple[Port, ...]
    crossings: tuple[Crossing, ...]
    # For each strand, the two crossing IDs encountered in oriented order.
    crossing_order_by_strand: tuple[tuple[str, tuple[str, str]], ...]

@dataclass(frozen=True)
class R3Certificate:
    before: State
    after: State
    # Explicit strand-height order, highest first.
    height_order: tuple[str, str, str]

def _state_errors(state: State, label: str, expected_strands: set[str]) -> list[str]:
    errors: list[str] = []
    if not isinstance(state.ports, tuple) or len(state.ports) != 6:
        return [f"{label}: exactly six boundary ports are required"]
    if not isinstance(state.crossings, tuple) or len(state.crossings) != 3:
        return [f"{label}: exactly three crossings are required"]
    port_ids = [p.id for p in state.ports]
    if any(not isinstance(x, str) or not x.strip() for x in port_ids):
        errors.append(f"{label}: port IDs must be non-empty strings")
    if len(set(port_ids)) != 6:
        errors.append(f"{label}: port IDs must be distinct")
    if any(p.strand not in expected_strands for p in state.ports):
        errors.append(f"{label}: every port must belong to one of the three strands")
    if any(type(p.direction) is not int or p.direction not in (-1, 1) for p in state.ports):
        errors.append(f"{label}: each port direction must be +1 or -1")
    counts = {s: sum(p.strand == s for p in state.ports) for s in expected_strands}
    if any(n != 2 for n in counts.values()):
        errors.append(f"{label}: each of the three strands must meet the boundary twice")
    for strand in expected_strands:
        directions = [p.direction for p in state.ports if p.strand == strand]
        if len(directions) == 2 and sorted(directions) != [-1, 1]:
            errors.append(f"{label}/{strand}: one incoming and one outgoing boundary port are required")
    if not isinstance(state.crossing_order_by_strand, tuple) or len(state.crossing_order_by_strand) != 3:
        errors.append(f"{label}: crossing order must be supplied for all three strands")
        return errors
    order_keys = [row[0] for row in state.crossing_order_by_strand
                  if isinstance(row, tuple) and len(row) == 2]
    if len(order_keys) != 3 or set(order_keys) != expected_strands:
        errors.append(f"{label}: crossing order must name each strand exactly once")
    crossing_ids = [c.id for c in state.crossings]
    if any(not isinstance(x, str) or not x.strip() for x in crossing_ids):
        errors.append(f"{label}: crossing IDs must be non-empty strings")
    if len(set(crossing_ids)) != 3:
        errors.append(f"{label}: crossing IDs must be distinct")
    observed: set[frozenset[str]] = set()
    for c in state.crossings:
        if not isinstance(c.strands, tuple) or len(c.strands) != 2:
            errors.append(f"{label}/{c.id}: crossing must involve exactly two strands")
            continue
        pair = frozenset(c.strands)
        if len(pair) != 2 or not pair <= expected_strands:
            errors.append(f"{label}/{c.id}: crossing must involve two distinct declared strands")
            continue
        if pair in observed:
            errors.append(f"{label}: a pair of strands crosses more than once")
        observed.add(pair)
        if c.over not in pair:
            errors.append(f"{label}/{c.id}: over-strand must be one of the incident strands")
        if type(c.sign) is not int or c.sign not in (-1, 1):
            errors.append(f"{label}/{c.id}: sign must be integer +1 or -1")
    if observed != {frozenset(p) for p in combinations(expected_strands, 2)}:
        errors.append(f"{label}: each pair of the three strands must cross exactly once")
    if len(crossing_ids) == 3 and len(set(crossing_ids)) == 3:
        by_id = {crossing.id: crossing for crossing in state.crossings}
        for strand, sequence in state.crossing_order_by_strand:
            if (not isinstance(sequence, tuple) or len(sequence) != 2
                    or any(cid not in by_id for cid in sequence)
                    or len(set(sequence)) != 2):
                errors.append(f"{label}/{strand}: order must contain its two distinct incident crossing IDs")
                continue
            if any(strand not in by_id[cid].strands for cid in sequence):
                errors.append(f"{label}/{strand}: order contains a crossing not incident to this strand")
    return errors

def validate_r3(cert: R3Certificate) -> list[str]:
    if not isinstance(cert, R3Certificate):
        return ["certificate must be an R3Certificate"]
    if not isinstance(cert.height_order, tuple) or len(cert.height_order) != 3:
        return ["height_order must list the three strands exactly once"]
    if any(not isinstance(s, str) or not s.strip() for s in cert.height_order):
        return ["height_order entries must be non-empty strings"]
    strands = set(cert.height_order)
    if len(strands) != 3:
        return ["height_order must contain three distinct strands"]
    errors = _state_errors(cert.before, "before", strands)
    errors += _state_errors(cert.after, "after", strands)
    if errors:
        return errors
    # The port IDs and their cyclic order are fixed by tuple order.
    before_boundary = tuple((p.id, p.strand, p.direction) for p in cert.before.ports)
    after_boundary = tuple((p.id, p.strand, p.direction) for p in cert.after.ports)
    if before_boundary != after_boundary:
        errors.append("before/after must preserve the six oriented boundary ports in cyclic order")
    rank = {strand: i for i, strand in enumerate(cert.height_order)}
    for label, state in (("before", cert.before), ("after", cert.after)):
        for c in state.crossings:
            expected_over = min(c.strands, key=lambda s: rank[s])
            if c.over != expected_over:
                errors.append(f"{label}/{c.id}: over/under data contradicts the declared total height order")
    before_by_pair = {frozenset(c.strands): c for c in cert.before.crossings}
    after_by_pair = {frozenset(c.strands): c for c in cert.after.crossings}
    if set(before_by_pair) == set(after_by_pair):
        before_id_to_pair = {c.id: pair for pair, c in before_by_pair.items()}
        after_id_to_pair = {c.id: pair for pair, c in after_by_pair.items()}
        for pair, old in before_by_pair.items():
            new = after_by_pair[pair]
            if old.over != new.over:
                errors.append(f"crossing pair {sorted(pair)} changes over/under relation")
            if old.sign != new.sign:
                errors.append(f"crossing pair {sorted(pair)} changes oriented sign")
        before_order = dict(cert.before.crossing_order_by_strand)
        after_order = dict(cert.after.crossing_order_by_strand)
        for strand in strands:
            old_sequence = before_order.get(strand, ())
            new_sequence = after_order.get(strand, ())
            if len(old_sequence) == 2 and len(new_sequence) == 2:
                old_pairs = tuple(before_id_to_pair.get(cid) for cid in old_sequence)
                new_pairs = tuple(after_id_to_pair.get(cid) for cid in new_sequence)
                if any(pair is None for pair in old_pairs + new_pairs):
                    errors.append(f"strand {strand}: crossing-order correspondence is incomplete")
                elif new_pairs != tuple(reversed(old_pairs)):
                    errors.append(f"strand {strand}: R3 must reverse the order of its two crossings")
    return errors

def require_valid_r3(cert: R3Certificate) -> None:
    errors = validate_r3(cert)
    if errors:
        raise ValueError("; ".join(errors))
