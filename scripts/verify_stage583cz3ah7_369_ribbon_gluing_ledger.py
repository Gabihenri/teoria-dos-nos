#!/usr/bin/env python3
"""AH.7.369: auditable gluing ledger for two connected ribbon patches.

The two ribbon cores retain their own (alpha, sigma) permutations. The seam
is recorded as a separate reversed boundary-state bijection. This is an
explicit combinatorial gluing ledger, NOT a claim that the disjoint union
(alpha, sigma) is the rotation system of the glued surface.
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent
_SPEC = importlib.util.spec_from_file_location(
    "ah7367", ROOT / "verify_stage583cz3ah7_367_ribbon_patch_boundaries.py"
)
_AH367 = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_AH367)


def _require_patch(surface, name):
    required = {
        "darts", "vertices", "edges", "boundary_components",
        "euler_characteristic", "genus", "alpha", "sigma", "boundary_cycles",
    }
    missing = required - set(surface)
    if missing:
        raise ValueError(f"patch {name} missing fields: {sorted(missing)}")
    if surface["boundary_components"] != len(surface["boundary_cycles"]):
        raise ValueError(f"patch {name} has inconsistent boundary-cycle count")
    if surface["euler_characteristic"] != surface["vertices"] - surface["edges"]:
        raise ValueError(f"patch {name} has inconsistent Euler characteristic")


def _tagged_permutation(surface, key, tag):
    return [
        [[tag, dart], [tag, image]]
        for dart, image in surface[key].items()
    ]


def certify_ribbon_gluing(surface_a, surface_b, cycle_a, cycle_b, shift=0):
    """Glue one genuine boundary circle from each connected orientable patch.

    The boundary circles must have the same number of states. A common
    subdivision must be constructed before calling this function otherwise.
    The returned alpha/sigma data are the tagged disjoint union of the two
    patch cores; the seam bijection is stored separately.
    """
    _require_patch(surface_a, "A")
    _require_patch(surface_b, "B")

    ca = tuple(cycle_a)
    cb = tuple(cycle_b)
    boundaries_a = {tuple(c) for c in surface_a["boundary_cycles"]}
    boundaries_b = {tuple(c) for c in surface_b["boundary_cycles"]}
    if ca not in boundaries_a:
        raise ValueError("selected cycle is not a boundary component of patch A")
    if cb not in boundaries_b:
        raise ValueError("selected cycle is not a boundary component of patch B")
    if not ca or not cb:
        raise ValueError("selected boundary cycles must be nonempty")
    if len(ca) != len(cb):
        raise ValueError("selected boundary cycles must have equal lengths")
    if len(set(ca)) != len(ca) or len(set(cb)) != len(cb):
        raise ValueError("selected boundary cycles must have distinct states")

    n = len(ca)
    k = shift % n
    seam = [[["A", ca[i]], ["B", cb[(k - i) % n]]] for i in range(n)]
    if len({tuple(pair[0]) for pair in seam}) != n:
        raise AssertionError("A-side seam map is not injective")
    if len({tuple(pair[1]) for pair in seam}) != n:
        raise AssertionError("B-side seam map is not injective")

    remaining_a = [list(c) for c in surface_a["boundary_cycles"] if tuple(c) != ca]
    remaining_b = [list(c) for c in surface_b["boundary_cycles"] if tuple(c) != cb]
    remaining = (
        [{"patch": "A", "cycle": c} for c in remaining_a]
        + [{"patch": "B", "cycle": c} for c in remaining_b]
    )

    chi = surface_a["euler_characteristic"] + surface_b["euler_characteristic"]
    b = surface_a["boundary_components"] + surface_b["boundary_components"] - 2
    numerator = 2 - b - chi
    if numerator < 0 or numerator % 2:
        raise ValueError("glued Euler data incompatible with connected orientable surface")
    genus = numerator // 2
    genus_sum = surface_a["genus"] + surface_b["genus"]
    if genus != genus_sum:
        raise AssertionError("Euler genus disagrees with genus additivity")

    return {
        "seam": {
            "orientation": "reversing",
            "shift": k,
            "paired_states": seam,
            "paired_state_count": n,
        },
        "remaining_boundary_cycles": remaining,
        "topology": {
            "connected": True,
            "orientable": True,
            "boundary_components": b,
            "euler_characteristic": chi,
            "genus": genus,
            "genus_sum_check": genus_sum,
        },
        "ribbon_core_data": {
            "alpha_disjoint_union": (
                _tagged_permutation(surface_a, "alpha", "A")
                + _tagged_permutation(surface_b, "alpha", "B")
            ),
            "sigma_disjoint_union": (
                _tagged_permutation(surface_a, "sigma", "A")
                + _tagged_permutation(surface_b, "sigma", "B")
            ),
            "interpretation": (
                "tagged disjoint union of the two patch cores only; "
                "not a rotation system of the glued surface"
            ),
        },
        "scope": (
            "one-boundary-component gluing ledger, reversed seam bijection, "
            "remaining boundary cycles and Euler/genus certificate; "
            "does not reconstruct a single quotient (alpha, sigma) map"
        ),
    }


def disk_patch():
    return _AH367.analyze_ribbon_patch([("a",), ("b",)], [("a", "b")])


def annulus_patch():
    return _AH367.analyze_ribbon_patch([("a", "b")], [("a", "b")])


def verify():
    disk_a = disk_patch()
    disk_b = disk_patch()
    sphere = certify_ribbon_gluing(
        disk_a, disk_b, disk_a["boundary_cycles"][0], disk_b["boundary_cycles"][0]
    )
    annulus_a = annulus_patch()
    annulus_b = annulus_patch()
    annulus = certify_ribbon_gluing(
        annulus_a, annulus_b,
        annulus_a["boundary_cycles"][0], annulus_b["boundary_cycles"][1]
    )
    assert sphere["topology"] == {
        "connected": True, "orientable": True, "boundary_components": 0,
        "euler_characteristic": 2, "genus": 0, "genus_sum_check": 0,
    }
    assert annulus["topology"] == {
        "connected": True, "orientable": True, "boundary_components": 2,
        "euler_characteristic": 0, "genus": 0, "genus_sum_check": 0,
    }
    return {
        "disk_plus_disk": sphere["topology"],
        "annulus_plus_annulus": annulus["topology"],
        "scope": sphere["scope"],
    }


if __name__ == "__main__":
    print(verify())
