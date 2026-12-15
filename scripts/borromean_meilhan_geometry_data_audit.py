#!/usr/bin/env python3
"""Audit what the current Meilhan transcription does and does not determine.

The incidence table and cyclic over/under Gauss words determine the abstract
4-valent graph, but do not store cyclic order of the four darts at crossings.
Enumerate all local rotations and identify spherical embeddings. This is not
a claim that the printed figure itself lacks enough visual information.
"""
from borromean_meilhan_rotation_system import CROSSINGS, build_alpha, dart, cycles, rotation_for

EPSILON = (1, 1, 1, -1, -1, -1)

def audit():
    universe = [dart(c, k, s) for c in CROSSINGS for k in ('U', 'O') for s in ('in', 'out')]
    alpha = build_alpha()
    assert len(universe) == 24 and len(alpha) == 24
    records = []
    for mask in range(1 << len(CROSSINGS)):
        sigma = rotation_for(mask)
        phi = {d: sigma[alpha[d]] for d in universe}
        faces = cycles(phi, universe)
        records.append({'mask': mask, 'face_count': len(faces), 'face_lengths': sorted(map(len, faces)), 'euler_characteristic': len(CROSSINGS)-12+len(faces)})
    sphere = [r for r in records if r['euler_characteristic'] == 2]
    assert len(records) == 64
    assert [r['mask'] for r in sphere] == [7, 56]
    assert all(r['face_count'] == 8 and r['face_lengths'] == [3]*8 for r in sphere)
    conditional_mask = sum((1 << i) for i, e in enumerate(EPSILON) if e == 1)
    opposite_mask = 63 ^ conditional_mask
    assert conditional_mask == 7 and opposite_mask == 56
    return {'rotation_systems_enumerated':64,'spherical_rotation_masks':[r['mask'] for r in sphere],
            'spherical_face_counts':[r['face_count'] for r in sphere],
            'spherical_face_lengths':[r['face_lengths'] for r in sphere],
            'algebraic_epsilon_vector':list(EPSILON),'mask_under_declared_calibration':conditional_mask,
            'mask_under_opposite_calibration':opposite_mask,'input_contains_local_rotation_bits':False}

def main():
    result = audit()
    print('All 64 local rotation systems enumerated: PASS')
    print('Exactly two spherical embeddings remain, masks 7 and 56: PASS')
    print('Both have eight triangular faces and Euler characteristic 2: PASS')
    print('Mask 7 depends on declared calibration; opposite calibration gives mask 56: PASS')
    print('No independent pixel-level extraction of local rotations was performed.')
    print('No claim that the printed diagram is intrinsically ambiguous.')
    print(result)

if __name__ == '__main__':
    main()
