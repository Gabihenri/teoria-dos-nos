#!/usr/bin/env python3
"""AH.7.369: permutation-level certificate for orientation-reversing ribbon sewing.

The output is a boundary sewing certificate. It does NOT construct the
quotient ribbon map (alpha, sigma).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_stage583cz3ah7_367_ribbon_patch_boundaries import analyze_ribbon_patch


def is_oriented_cycle_rotation(candidate, cycles):
    """Return whether candidate is a cyclic rotation of one listed cycle."""
    candidate = tuple(candidate)
    for cycle in cycles:
        cycle = tuple(cycle)
        if len(candidate) != len(cycle):
            continue
        if any(candidate == cycle[i:] + cycle[:i] for i in range(len(cycle))):
            return True
    return False


def certify_boundary_sewing(patch_a, patch_b, cycle_a, cycle_b, shift=0):
    """Certify an orientation-reversing cyclic identification of two phi-cycles.

    If phi_A(a_i)=a_(i+1) and phi_B(b_j)=b_(j+1), define
    tau(a_i)=b_(k-i). Then tau(phi_A(a_i))=phi_B^{-1}(tau(a_i)).
    """
    a = tuple(cycle_a)
    b = tuple(cycle_b)
    if not a or not b:
        raise ValueError("boundary cycles must be nonempty")
    if len(a) != len(b):
        raise ValueError("boundary cycles must have equal lengths")
    if len(set(a)) != len(a) or len(set(b)) != len(b):
        raise ValueError("each boundary cycle must have distinct darts")

    phi_a = patch_a.get("phi")
    phi_b = patch_b.get("phi")
    cycles_a = patch_a.get("boundary_cycles", [])
    cycles_b = patch_b.get("boundary_cycles", [])
    if not isinstance(phi_a, dict) or not isinstance(phi_b, dict):
        raise ValueError("patches must provide phi permutations")
    if not is_oriented_cycle_rotation(a, cycles_a):
        raise ValueError("cycle_a is not an oriented boundary cycle of patch A")
    if not is_oriented_cycle_rotation(b, cycles_b):
        raise ValueError("cycle_b is not an oriented boundary cycle of patch B")

    n = len(a)
    k = shift % n
    tau = {a[i]: b[(k - i) % n] for i in range(n)}
    inverse_phi_b = {phi_b[d]: d for d in phi_b}
    if len(inverse_phi_b) != len(phi_b):
        raise ValueError("phi_B must be a permutation")
    for dart in a:
        if dart not in phi_a or tau[dart] not in inverse_phi_b:
            raise ValueError("boundary dart is missing from its phi permutation")
        left = tau[phi_a[dart]]
        right = inverse_phi_b[tau[dart]]
        if left != right:
            raise AssertionError("orientation-reversing equivariance failed")

    pairs = [[dart, tau[dart]] for dart in a]
    if len({x for x, _ in pairs}) != n or len({y for _, y in pairs}) != n:
        raise AssertionError("sewing map is not bijective")
    return {
        "pairs": pairs,
        "tau": [[x, tau[x]] for x in a],
        "length": n,
        "shift": k,
        "orientation": "reversing",
        "anti_equivariance": "tau o phi_A = inverse(phi_B) o tau",
        "verified": True,
    }


def disk_patch():
    return analyze_ribbon_patch([("a",), ("b",)], [("a", "b")])


def verify():
    a = disk_patch()
    b = disk_patch()
    ca = tuple(a["boundary_cycles"][0])
    cb = tuple(b["boundary_cycles"][0])
    certificates = [
        certify_boundary_sewing(a, b, ca, cb, shift=k)
        for k in range(len(ca))
    ]
    assert all(c["verified"] for c in certificates)
    return {
        "tested_shifts": len(certificates),
        "boundary_length": len(ca),
        "anti_equivariance": "tau o phi_A = inverse(phi_B) o tau",
        "scope": "permutation-level orientation-reversing boundary sewing; quotient (alpha, sigma) not reconstructed",
    }


if __name__ == "__main__":
    print(verify())
