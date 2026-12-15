#!/usr/bin/env python3
"""Audit the local ray-order convention used in Stage 292.

The determinant and cyclic ray order are planar geometric data. The assignment
of a Wirtinger conjugation exponent to one of the two cyclic orders remains a
convention choice until the positive meridian and 3D crossing convention are
derived together. This script checks planar consistency only.
"""
from itertools import product
from math import atan2, pi

def local_data(over_orientation, under_orientation, plane_orientation):
    assert over_orientation in (-1, 1) and under_orientation in (-1, 1)
    assert plane_orientation in (-1, 1)
    t_o = (over_orientation, 0)
    t_u = (0, under_orientation)
    determinant = t_o[0] * t_u[1] - t_o[1] * t_u[0]
    candidate_bit = 1 if plane_orientation * determinant > 0 else 0
    rays = {'O_out': t_o, 'O_in': (-t_o[0], -t_o[1]), 'U_out': t_u, 'U_in': (-t_u[0], -t_u[1])}
    def angle(item):
        x, y = item[1]
        return (plane_orientation * atan2(y, x)) % (2 * pi)
    cyclic = [name for name, _ in sorted(rays.items(), key=angle)]
    start = cyclic.index('U_in')
    cyclic = cyclic[start:] + cyclic[:start]
    expected = ('U_in', 'O_out', 'U_out', 'O_in') if candidate_bit else ('U_in', 'O_in', 'U_out', 'O_out')
    assert tuple(cyclic) == expected
    return {'over_orientation': over_orientation, 'under_orientation': under_orientation,
            'plane_orientation': plane_orientation, 'determinant_sign': 1 if determinant > 0 else -1,
            'candidate_rotation_bit': candidate_bit, 'cyclic_order_from_U_in': cyclic}

def main():
    rows = [local_data(o, u, p) for p, o, u in product((-1, 1), repeat=3)]
    assert len(rows) == 8
    for row in rows:
        changes = (local_data(-row['over_orientation'], row['under_orientation'], row['plane_orientation']),
                   local_data(row['over_orientation'], -row['under_orientation'], row['plane_orientation']),
                   local_data(row['over_orientation'], row['under_orientation'], -row['plane_orientation']))
        for changed in changes:
            assert changed['candidate_rotation_bit'] == 1 - row['candidate_rotation_bit']
        both = local_data(-row['over_orientation'], -row['under_orientation'], row['plane_orientation'])
        assert both['candidate_rotation_bit'] == row['candidate_rotation_bit']
        assert both['cyclic_order_from_U_in'] == row['cyclic_order_from_U_in']
    print('Planar ray-order table: PASS (8 orientation cases)')
    print('Single reversals flip the planar cyclic order; double strand reversal preserves it.')
    print('The map from cyclic order to Wirtinger epsilon remains a declared calibration.')
    print('No independent extraction from Meilhan figure; no writhe signs inferred.')

if __name__ == '__main__':
    main()
