#!/usr/bin/env python3
"""AH.7.370: compose boundary cellulation gluing with ribbon reconstruction.

This is a constructive pipeline for two finite, oriented CW surface patches
whose selected boundary components exhaust their boundary and whose boundary
cycles have a common edge subdivision. It composes AH.7.365 and AH.7.366.
It does not convert arbitrary ribbon-core data from AH.7.367/.369.
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, ROOT / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_AH365 = _load("ah7365_pipeline", "verify_stage583cz3ah7_365_cellulation_quotient.py")
_AH366 = _load("ah7366_pipeline", "verify_stage583cz3ah7_366_ribbon_reconstruction.py")


def polygon_disk(prefix, n):
    """A single n-gon with its oriented boundary as the sole boundary cycle."""
    if not isinstance(n, int) or n < 3:
        raise ValueError("polygon disk requires n >= 3")
    vertices = [f"{prefix}v{i}" for i in range(n)]
    edges = {
        f"{prefix}e{i}": (vertices[i], vertices[(i + 1) % n])
        for i in range(n)
    }
    cycle = [(f"{prefix}e{i}", 1) for i in range(n)]
    return {
        "vertices": vertices,
        "edges": edges,
        "faces": [cycle],
        "boundary_cycles": [cycle],
    }


def glue_and_reconstruct(patch_a, patch_b, cycle_a, cycle_b, offset=0):
    """Glue two one-boundary CW patches, then recover (alpha, sigma)."""
    if len(patch_a["boundary_cycles"]) != 1 or len(patch_b["boundary_cycles"]) != 1:
        raise ValueError(
            "closed reconstruction pipeline currently requires exactly one "
            "boundary component on each patch"
        )
    quotient = _AH365.glue_cellulations(
        patch_a, patch_b, cycle_a, cycle_b, offset=offset
    )
    if quotient["boundary_components"] != 0:
        raise AssertionError("selected one-boundary patches did not close")
    ribbon = _AH366.reconstruct_ribbon_map(
        quotient["quotient_vertices"],
        quotient["quotient_edges"],
        quotient["face_boundaries"],
    )
    if (ribbon["vertices"], ribbon["edges"], ribbon["faces"]) != (
        quotient["vertices"], quotient["edges"], quotient["faces"]
    ):
        raise AssertionError("ribbon reconstruction changed CW cell counts")
    if ribbon["euler_characteristic"] != quotient["euler_characteristic"]:
        raise AssertionError("ribbon and CW Euler characteristics disagree")
    if len(ribbon["alpha"]) != 2 * quotient["edges"]:
        raise AssertionError("alpha does not pair exactly two darts per edge")
    if set(ribbon["alpha"].values()) != set(ribbon["alpha"]):
        raise AssertionError("alpha is not a permutation of the dart set")
    if any(ribbon["alpha"][ribbon["alpha"][d]] != d for d in ribbon["alpha"]):
        raise AssertionError("alpha is not an involution")
    if set(ribbon["sigma"].values()) != set(ribbon["sigma"]):
        raise AssertionError("sigma is not a permutation of the dart set")
    return {
        "cellulation": {
            "vertices": quotient["vertices"],
            "edges": quotient["edges"],
            "faces": quotient["faces"],
            "boundary_components": quotient["boundary_components"],
            "euler_characteristic": quotient["euler_characteristic"],
        },
        "ribbon": {
            "vertices": ribbon["vertices"],
            "edges": ribbon["edges"],
            "faces": ribbon["faces"],
            "components": ribbon["components"],
            "euler_characteristic": ribbon["euler_characteristic"],
            "genus": ribbon["genus"],
            "alpha_darts": len(ribbon["alpha"]),
            "sigma_cycles": len(ribbon["vertex_rotations"]),
            "face_cycles": len(ribbon["face_cycles"]),
            "ribbon_boundary_cycles": len(ribbon["ribbon_boundary_cycles"]),
        },
        "permutations": {
            "alpha": ribbon["alpha"],
            "sigma": ribbon["sigma"],
            "face_permutation": ribbon["phi"],
        },
        "conventions": {
            "alpha": "fixed-point-free edge-reversing involution",
            "face_permutation": "oriented face successor",
            "sigma": "face_permutation o alpha",
            "ribbon_boundary_permutation": "sigma o alpha = face_permutation",
        },
        "scope": (
            "constructive composition of AH.7.365 and AH.7.366 for two "
            "one-boundary oriented CW patches with matching subdivisions; "
            "not a general conversion of AH.7.367/.369 ribbon cores"
        ),
    }


def verify():
    checked = 0
    for n in range(3, 9):
        for offset in range(n):
            a, b = polygon_disk("A", n), polygon_disk("B", n)
            result = glue_and_reconstruct(
                a, b, a["boundary_cycles"][0], b["boundary_cycles"][0], offset
            )
            c, r = result["cellulation"], result["ribbon"]
            assert (c["vertices"], c["edges"], c["faces"]) == (n, n, 2)
            assert c["boundary_components"] == 0
            assert c["euler_characteristic"] == 2
            assert (r["vertices"], r["edges"], r["faces"]) == (n, n, 2)
            assert (r["components"], r["genus"], r["euler_characteristic"]) == (1, 0, 2)
            assert r["alpha_darts"] == 2 * n
            assert r["sigma_cycles"] == n
            assert r["face_cycles"] == 2
            assert r["ribbon_boundary_cycles"] == 2
            checked += 1
    return {
        "polygon_sizes": list(range(3, 9)),
        "cyclic_offsets_per_size": "all",
        "gluing_reconstruction_cases": checked,
        "expected_topology": {"components": 1, "genus": 0, "chi": 2},
        "scope": (
            "finite exact verification of the AH.7.365 -> AH.7.366 pipeline "
            "on polygonal disk pairs; no claim for arbitrary CW patches"
        ),
    }


if __name__ == "__main__":
    print(verify())
