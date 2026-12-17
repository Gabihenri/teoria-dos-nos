#!/usr/bin/env python3
"""Validate the topology and recurrence match of externally computed PD fixtures.

This script does not recompute Jones polynomials. It checks PD incidence,
crossing count, link component count, and agreement of recorded Regina
coefficients with the independently implemented recurrence.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from scripts.verify_residual_twist_degree_obstruction import residual_jones_polynomial

FIXTURE = Path(__file__).resolve().parents[1] / 'data' / 'residual_twist_trefoil_pd_external_checks.json'


def load_fixture() -> dict[str, Any]:
    return json.loads(FIXTURE.read_text(encoding='utf-8'))


def pd_component_count(pd: list[list[int]]) -> int:
    parent: dict[int, int] = {}

    def find(x: int) -> int:
        parent.setdefault(x, x)
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for crossing in pd:
        if len(crossing) != 4 or len(set(crossing)) != 4:
            raise ValueError('each crossing must have four distinct edge labels')
        a, b, c, d = crossing
        union(a, c)
        union(b, d)
    return len({find(x) for x in parent})


def validate_case(case: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    L = case['L']
    pd = case['pd_one_based']
    n = len(pd)
    labels = [edge for crossing in pd for edge in crossing]
    counts = {edge: labels.count(edge) for edge in set(labels)}
    if any(count != 2 for count in counts.values()):
        errors.append('each PD edge label must occur exactly twice')
    if set(counts) != set(range(1, 2 * n + 1)):
        errors.append('PD edge labels must be exactly 1..2n')
    if case['crossing_count'] != n or n != L + 2:
        errors.append('crossing count must equal L+2 and match PD length')
    try:
        components = pd_component_count(pd)
    except ValueError as exc:
        errors.append(str(exc))
        components = -1
    if components != case['component_count']:
        errors.append('PD component count disagrees with recorded Regina count')
    expected = residual_jones_polynomial(L)
    recorded = dict(case['regina_jones_coefficients'])
    if recorded != expected:
        errors.append('recorded Regina Jones coefficients differ from recurrence')
    if not case['exact_match_to_reported_recurrence']:
        errors.append('external diagram check did not report an exact match')
    return errors


def validate_all() -> list[tuple[int, list[str]]]:
    fixture = load_fixture()
    return [(case['L'], validate_case(case)) for case in fixture['cases']]


if __name__ == '__main__':
    results = validate_all()
    for length, errors in results:
        print(f'L={length}: ' + ('PASS' if not errors else '; '.join(errors)))
    if any(errors for _, errors in results):
        raise SystemExit(1)
    print('All external PD fixtures are structurally valid and match the recurrence data.')
