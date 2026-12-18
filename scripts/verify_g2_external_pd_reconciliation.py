#!/usr/bin/env python3
"""Reconcile the externally imported G2 port ledger with its three PD codes.

This is a consistency audit of external artifacts, not an independent
redrawing of the Carmi-Cohen source figure.
"""
from __future__ import annotations

import json
from collections import defaultdict
from itertools import product
from math import comb
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.verify_carmi_cohen_g2_bracket import (
    INITIAL, CLAIMED_FIXED_CLASP, ACTUAL_PICTURED_ENDPOINT,
)

FIXTURE = ROOT / "data" / "carmi_cohen_g2_external_port_transcription_L3.json"
CROSSINGS = ["a", "b", "c", "d", "z0", "z1", "z2"]
STATES = {
    "omega1": INITIAL,
    "omega5_fixed_orientation": ACTUAL_PICTURED_ENDPOINT,
    "claimed_fixed_clasp_target": CLAIMED_FIXED_CLASP,
}
# Barnett's horizontal, unoriented closure: pair the upper ends and pair
# the lower ends as encoded by the imported port ledger.
HORIZONTAL_CLOSURE = [["a", 1, "c", 1], ["b", 3, "d", 3]]
EXPECTED_BRACKETS = {
    "omega1": {-15: 1, -11: -1, -7: 2, -3: -1, 1: 2, 5: -1},
    "claimed_fixed_clasp_target": {-5: 1, -1: 1},
    "omega5_fixed_orientation": {-9: 1, -5: -1, -1: 2, 3: -1, 7: 2, 11: -1},
}


def load_fixture():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def source_neighbours(data):
    """Return each crossing's four neighbours in the imported port order."""
    neighbours = {name: [None] * 4 for name in CROSSINGS}
    for left, lp, right, rp in data["connections"]:
        if neighbours[left][lp] is not None or neighbours[right][rp] is not None:
            raise AssertionError("a source port is assigned more than once")
        neighbours[left][lp] = right
        neighbours[right][rp] = left
    for left, lp, right, rp in HORIZONTAL_CLOSURE:
        if neighbours[left][lp] is not None or neighbours[right][rp] is not None:
            raise AssertionError("a closure port is assigned more than once")
        neighbours[left][lp] = right
        neighbours[right][rp] = left
    if any(any(value is None for value in ports) for ports in neighbours.values()):
        raise AssertionError("source port map plus horizontal closure is incomplete")
    return neighbours


def pd_neighbours(pd):
    occurrences = defaultdict(list)
    for ci, crossing in enumerate(pd):
        if len(crossing) != 4:
            raise AssertionError("each PD crossing must have four entries")
        for pi, edge in enumerate(crossing):
            occurrences[edge].append((ci, pi))
    if any(len(items) != 2 for items in occurrences.values()):
        raise AssertionError("every PD edge label must occur exactly twice")
    result = []
    for ci, crossing in enumerate(pd):
        row = []
        for edge in crossing:
            endpoints = occurrences[edge]
            other = endpoints[1] if endpoints[0][0] == ci else endpoints[0]
            row.append(CROSSINGS[other[0]])
        result.append(row)
    return result


def reconcile_state(data, state_name, pd):
    source = source_neighbours(data)
    encoded = pd_neighbours(pd)
    if len(pd) != len(CROSSINGS):
        raise AssertionError("PD crossing count differs from source crossing ledger")
    rotations = {}
    under_pairs = {}
    for ci, name in enumerate(CROSSINGS):
        candidates = [
            shift for shift in range(4)
            if all(encoded[ci][j] == source[name][(j + shift) % 4] for j in range(4))
        ]
        if len(candidates) != 1:
            raise AssertionError(f"{state_name}/{name}: expected one cyclic port rotation, got {candidates}")
        shift = candidates[0]
        rotations[name] = shift
        # The external PD convention states that positions 0 and 2 are the
        # under-strand. Convert those positions back to imported source ports.
        under = sorted((shift % 4, (shift + 2) % 4))
        fixture_under = sorted(data["overstrand_pairs"][state_name][name][1])
        if under != fixture_under:
            raise AssertionError(
                f"{state_name}/{name}: PD under-pair {under} != imported under-pair {fixture_under}"
            )
        under_pairs[name] = under
    return {"rotations": rotations, "under_pairs": under_pairs}


def cycle_count(pd, state):
    """Count smoothing circles by explicit degree-two cycle tracing."""
    occurrences = defaultdict(list)
    for ci, crossing in enumerate(pd):
        for pi, edge in enumerate(crossing):
            occurrences[edge].append((ci, pi))
    adjacency = defaultdict(list)
    for endpoints in occurrences.values():
        if len(endpoints) != 2:
            raise AssertionError("invalid PD edge incidence")
        left, right = endpoints
        adjacency[left].append(right)
        adjacency[right].append(left)
    for ci, crossing in enumerate(pd):
        pairs = ((0, 1), (2, 3)) if state[ci] == 0 else ((1, 2), (3, 0))
        for p, q in pairs:
            left, right = (ci, p), (ci, q)
            adjacency[left].append(right)
            adjacency[right].append(left)
    if any(len(neighbours) != 2 for neighbours in adjacency.values()):
        raise AssertionError("smoothing graph is not 2-regular")
    seen = set()
    circles = 0
    for start in adjacency:
        if start in seen:
            continue
        circles += 1
        previous = None
        current = start
        while current not in seen:
            seen.add(current)
            options = adjacency[current]
            nxt = options[0] if options[0] != previous else options[1]
            previous, current = current, nxt
    return circles


def independent_bracket(pd):
    """Independent traversal-based state sum with delta=-A^2-A^-2."""
    result = defaultdict(int)
    n = len(pd)
    for state in product((0, 1), repeat=n):
        circles = cycle_count(pd, state)
        exponent = n - 2 * sum(state)
        power = circles - 1
        for j in range(power + 1):
            result[exponent + 2 * j - 2 * (power - j)] += (
                (-1) ** power * comb(power, j)
            )
    return {exponent: coefficient for exponent, coefficient in sorted(result.items()) if coefficient}


def audit():
    data = load_fixture()
    results = {}
    for name, pd in STATES.items():
        reconciliation = reconcile_state(data, name, pd)
        bracket = independent_bracket(pd)
        if bracket != EXPECTED_BRACKETS[name]:
            raise AssertionError(f"{name}: independent state sum mismatch: {bracket}")
        results[name] = {
            "cyclic_port_rotations": reconciliation["rotations"],
            "understrand_pairs_match_imported_ledger": True,
            "bracket": bracket,
            "span": max(bracket) - min(bracket),
        }
    return {
        "closure": "horizontal",
        "crossing_order": CROSSINGS,
        "states": results,
        "scope": "external port/PD reconciliation and independent bracket arithmetic only",
        "source_figure_independently_reconstructed": False,
        "planarity_independently_certified": False,
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
