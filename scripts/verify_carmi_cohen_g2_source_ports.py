#!/usr/bin/env python3
"""Validate imported port-level bookkeeping for the L=3 G2 source audit.

This checks incidence and the reported fixed-orientation crossing changes.
It does not verify that the imported port map matches the PDF artwork.
"""
from __future__ import annotations

import json
from pathlib import Path

FIXTURE = Path(__file__).resolve().parents[1] / 'data' / 'carmi_cohen_g2_external_port_transcription_L3.json'


def load_fixture():
    return json.loads(FIXTURE.read_text(encoding='utf-8'))


def validate_fixture() -> list[str]:
    data = load_fixture()
    errors: list[str] = []
    crossings = data['crossings']
    incidence = {(name, port): 0 for name in crossings for port in range(4)}
    for left, left_port, right, right_port in data['connections']:
        for key in ((left, left_port), (right, right_port)):
            if key not in incidence:
                errors.append(f'unknown crossing port: {key}')
            else:
                incidence[key] += 1
    for name, port in data['boundary_ports']:
        key = (name, port)
        if key not in incidence:
            errors.append(f'unknown boundary port: {key}')
        else:
            incidence[key] += 1
    if any(count != 1 for count in incidence.values()):
        errors.append('each crossing port must occur exactly once in an internal edge or boundary')

    def pair_partition(pairs):
        flat = [port for pair in pairs for port in pair]
        return len(pairs) == 2 and sorted(flat) == [0, 1, 2, 3] and all(
            (pair[0] - pair[1]) % 4 == 2 for pair in pairs
        )

    states = data['overstrand_pairs']
    for state_name, crossing_map in states.items():
        if set(crossing_map) != set(crossings):
            errors.append(f'{state_name}: crossing labels do not match')
            continue
        for crossing, pairs in crossing_map.items():
            if not pair_partition(pairs):
                errors.append(f'{state_name}/{crossing}: over/under pairs are not opposite partitions')

    def over_pair(state, crossing):
        return tuple(sorted(states[state][crossing][0]))

    expected_switches = {'a', 'b', 'c', 'd', 'z0'}
    actual_switches = {name for name in crossings if
                       over_pair('omega1', name) != over_pair('omega5_fixed_orientation', name)}
    if actual_switches != expected_switches:
        errors.append(f'omega1 -> omega5 switch set mismatch: {sorted(actual_switches)}')
    claimed_switches = {name for name in crossings if
                        over_pair('omega1', name) != over_pair('claimed_fixed_clasp_target', name)}
    if claimed_switches != {'z0'}:
        errors.append(f'claimed fixed-clasp target should switch only z0: {sorted(claimed_switches)}')

    signs = data['fixed_orientation_signs']
    if signs['omega1']['clasps'] != ['-', '-', '-', '-'] or signs['omega5']['clasps'] != ['+', '+', '+', '+']:
        errors.append('fixed-orientation clasp sign table does not encode four clasp flips')
    if signs['omega5']['residual'] != ['+', '-', '-'] or signs['claimed_fixed_clasp_target']['residual'] != ['+', '-', '-']:
        errors.append('residual sign table mismatch')
    if signs['claimed_fixed_clasp_target']['clasps'] != signs['omega1']['clasps']:
        errors.append('claimed target must keep all four clasp signs fixed')
    return errors


if __name__ == '__main__':
    problems = validate_fixture()
    if problems:
        raise SystemExit('\n'.join(problems))
    print('PASS: all 28 crossing ports are accounted for exactly once.')
    print('PASS: fixed-orientation omega1 -> omega5 switches four clasps and z0.')
    print('PASS: claimed same-clasp target switches z0 only.')
    print('LIMIT: source-figure transcription remains externally supplied.')
