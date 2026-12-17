import importlib.util
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

M367 = load("ah7367", ROOT / "verify_stage583cz3ah7_367_ribbon_patch_boundaries.py")
M = load("ah7369", ROOT / "verify_stage583cz3ah7_369_boundary_sewing.py")


def cycle_patch(cycle):
    # One abstract boundary cycle with the declared successor permutation.
    cycle = tuple(cycle)
    return {"phi": {cycle[i]: cycle[(i + 1) % len(cycle)] for i in range(len(cycle))},
            "boundary_cycles": [list(cycle)]}


def test_anti_equivariance_for_zero_shift():
    a = cycle_patch(("a", "b", "c", "d"))
    b = cycle_patch(("w", "x", "y", "z"))
    r = M.certify_boundary_sewing(a, b, ("a", "b", "c", "d"), ("w", "x", "y", "z"))
    assert r["pairs"] == [["a", "w"], ["b", "z"], ["c", "y"], ["d", "x"]]
    assert r["verified"] is True


def test_all_shifts_satisfy_reversing_equivariance():
    a = cycle_patch(tuple("abcde"))
    b = cycle_patch(tuple("uvwxy"))
    for shift in range(5):
        r = M.certify_boundary_sewing(a, b, tuple("abcde"), tuple("uvwxy"), shift)
        tau = dict((x, y) for x, y in r["tau"])
        phi_a = a["phi"]
        phi_b_inv = {v: k for k, v in b["phi"].items()}
        assert all(tau[phi_a[x]] == phi_b_inv[tau[x]] for x in tau)


def test_cyclic_rotation_of_boundary_start_is_accepted():
    a = cycle_patch(("a", "b", "c", "d"))
    b = cycle_patch(("w", "x", "y", "z"))
    r = M.certify_boundary_sewing(a, b, ("c", "d", "a", "b"), ("y", "z", "w", "x"))
    assert r["verified"]


def test_reversed_cycle_orientation_is_not_silently_accepted():
    a = cycle_patch(("a", "b", "c", "d"))
    b = cycle_patch(("w", "x", "y", "z"))
    with pytest.raises(ValueError, match="oriented boundary cycle"):
        M.certify_boundary_sewing(a, b, ("a", "b", "c", "d"), ("w", "z", "y", "x"))


def test_cycle_must_belong_to_patch():
    a = cycle_patch(("a", "b", "c"))
    b = cycle_patch(("x", "y", "z"))
    with pytest.raises(ValueError, match="not an oriented boundary cycle"):
        M.certify_boundary_sewing(a, b, ("a", "b", "unknown"), ("x", "y", "z"))


def test_unequal_lengths_rejected():
    with pytest.raises(ValueError, match="equal lengths"):
        M.certify_boundary_sewing(cycle_patch(("a", "b")), cycle_patch(("x",)), ("a", "b"), ("x",))


def test_duplicate_darts_rejected():
    with pytest.raises(ValueError, match="distinct darts"):
        M.certify_boundary_sewing(cycle_patch(("a", "b")), cycle_patch(("x", "y")), ("a", "a"), ("x", "y"))


def test_empty_cycle_rejected():
    with pytest.raises(ValueError, match="nonempty"):
        M.certify_boundary_sewing(cycle_patch(("a",)), cycle_patch(("x",)), (), ("x",))


def test_real_ribbon_patch_boundary_cycle_is_accepted():
    patch_a = M367.disk_patch()
    patch_b = M367.disk_patch()
    ca = tuple(patch_a["boundary_cycles"][0])
    cb = tuple(patch_b["boundary_cycles"][0])
    result = M.certify_boundary_sewing(patch_a, patch_b, ca, cb)
    assert result["verified"]
