#!/usr/bin/env python3
"""Stage 326: derive the induced cusp orientation from the 3D tetrahedra.

Solve the orientation signs of the eight tetrahedra from all face pairings.
Then compare the boundary orientation of each truncation face with the
coherent cusp-triangle orientation from Stage 299. The initial orientation
of tetrahedron 0 is chosen +1, so the remaining global sign is conventional.
"""
import json
from collections import deque
from pathlib import Path

import borromean_semisimplicial_core as core
import borromean_strand_cusp_edge_orbits as cusp

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "certificados/borromean_stage326_ambient_to_cusp_orientation.json"


def permutation_sign(values):
    inversions = sum(
        values[i] > values[j]
        for i in range(len(values))
        for j in range(i + 1, len(values))
    )
    return -1 if inversions % 2 else 1


def face_orientation_relation(tet, face, target, image):
    source_vertices = tuple(map(int, face))
    target_vertices = tuple(sorted(map(int, image)))
    mapped_sequence = tuple(map(int, image))
    sign = permutation_sign(mapped_sequence)
    source_opposite = next(v for v in range(4) if v not in source_vertices)
    target_opposite = next(v for v in range(4) if v not in target_vertices)
    # o_target = factor * o_source, from reversal of induced face orientations.
    factor = -((-1) ** (source_opposite + target_opposite)) * sign
    return factor, source_opposite, target_opposite, sign


def solve_tetrahedron_orientations():
    adjacency = {t: [] for t in range(8)}
    records = []
    for tet, row in enumerate(core.ROWS):
        for face, raw in zip(core.FACES, row):
            target, image = core.parse(raw)
            factor, source_opp, target_opp, face_sign = face_orientation_relation(
                tet, face, target, image
            )
            adjacency[tet].append((target, factor))
            records.append({
                "source_tetrahedron": tet,
                "source_face": face,
                "target_tetrahedron": target,
                "target_face": "".join(sorted(image)),
                "face_map_image_sequence": image,
                "face_map_orientation_sign": face_sign,
                "source_opposite_vertex": source_opp,
                "target_opposite_vertex": target_opp,
                "orientation_transport_factor": factor
            })

    orientation = {0: 1}
    queue = deque([0])
    while queue:
        tet = queue.popleft()
        for target, factor in adjacency[tet]:
            required = orientation[tet] * factor
            if target in orientation:
                assert orientation[target] == required, (
                    "Inconsistent tetrahedron orientation", tet, target,
                    orientation[target], required
                )
            else:
                orientation[target] = required
                queue.append(target)
    assert set(orientation) == set(range(8))
    return orientation, records


def main():
    tetrahedron_orientation, face_records = solve_tetrahedron_orientations()

    induced_cusp_signs = {}
    ratios = {}
    for triangle in sorted(cusp.V):
        tet, ideal_vertex = triangle
        # The truncation face's outward normal points toward the removed ideal
        # vertex, opposite the outward normal of the original face opposite it.
        predicted = -tetrahedron_orientation[tet] * ((-1) ** ideal_vertex)
        induced_cusp_signs[triangle] = predicted
        ratios[triangle] = predicted * cusp.face_sign[triangle]

    ratio_set = set(ratios.values())
    assert len(induced_cusp_signs) == 24
    assert ratio_set in ({1}, {-1}), ratio_set

    # Every face pairing must induce opposite boundary orientations on the
    # two truncation edges, which is already encoded by the cusp face_signs.
    # The constant ratio proves that the 3D-induced cusp orientation and the
    # Stage 299 coherent surface orientation agree up to one global sign.
    alignment = next(iter(ratio_set))

    payload = {
        "stage": 326,
        "status": "ambient_tetrahedron_orientation_induces_cusp_orientation",
        "tetrahedron_orientation_signs": {
            str(t): tetrahedron_orientation[t] for t in sorted(tetrahedron_orientation)
        },
        "global_convention": "Orientation of tetrahedron 0 is set to +1; reversing all eight signs reverses the ambient and induced cusp orientations globally.",
        "face_pairings_checked": len(face_records),
        "face_pairing_orientation_data": face_records,
        "cusp_surface": {
            "triangles": len(cusp.V),
            "stage299_coherent_orientation_signs": [
                {"triangle": list(tv), "sign": cusp.face_sign[tv]}
                for tv in sorted(cusp.face_sign)
            ],
            "ambient_induced_orientation_signs": [
                {"triangle": list(tv), "sign": induced_cusp_signs[tv]}
                for tv in sorted(induced_cusp_signs)
            ],
            "constant_alignment_sign": alignment,
            "orientations_agree_up_to_global_sign": True
        },
        "checks": {
            "all_32_face_pairing_relations_consistent": True,
            "all_8_tetrahedra_oriented": True,
            "all_24_cusp_triangles_accounted_for": True,
            "single_global_alignment_between_cusp_orientations": True
        },
        "interpretation": "The coherent orientation of the knot-strand cusp from Stage 299 is exactly the boundary orientation induced by the oriented tetrahedra, up to the one global orientation choice of the 3-manifold.",
        "limitations": [
            "The initial orientation of tetrahedron 0 is conventional; no independent identification with the ambient orientation convention in Meilhan's diagram is supplied.",
            "The result does not identify the knot-strand cusp with m1, m2, or m3.",
            "It does not transport the positive meridian or oriented component direction through a marked ambient map.",
            "It is an orientation consistency certificate for the triangulation, not an isotopy or homeomorphism certificate."
        ],
        "verifier": "scripts/borromean_stage326_ambient_to_cusp_orientation.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Tetrahedron orientation signs:", tetrahedron_orientation)
    print("All 32 face-pairing orientation constraints: PASS")
    print("Cusp triangles checked:", len(induced_cusp_signs))
    print("Ambient-to-cusp orientation alignment sign:", alignment)
    print("Stage 326: 3D-INDUCED CUSP ORIENTATION CONSISTENT UP TO GLOBAL SIGN")


if __name__ == "__main__":
    main()
