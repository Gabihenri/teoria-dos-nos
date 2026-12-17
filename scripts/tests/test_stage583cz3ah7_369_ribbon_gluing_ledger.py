import importlib.util
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ah7369", ROOT / "verify_stage583cz3ah7_369_ribbon_gluing_ledger.py"
)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_disk_plus_disk_has_sphere_topology():
    result = M.verify()["disk_plus_disk"]
    assert (result["genus"], result["boundary_components"],
            result["euler_characteristic"]) == (0, 0, 2)


def test_annulus_plus_annulus_has_two_remaining_boundaries():
    result = M.verify()["annulus_plus_annulus"]
    assert (result["genus"], result["boundary_components"],
            result["euler_characteristic"]) == (0, 2, 0)


def test_seam_is_reversing_and_bijective_for_every_shift():
    a = M.disk_patch()
    b = M.disk_patch()
    ca, cb = a["boundary_cycles"][0], b["boundary_cycles"][0]
    for shift in range(len(ca)):
        result = M.certify_ribbon_gluing(a, b, ca, cb, shift)
        pairs = result["seam"]["paired_states"]
        assert len(pairs) == len(ca)
        assert len({tuple(pair[0]) for pair in pairs}) == len(ca)
        assert len({tuple(pair[1]) for pair in pairs}) == len(ca)
        assert result["seam"]["orientation"] == "reversing"


def test_only_selected_boundary_components_are_consumed():
    a = M.annulus_patch()
    b = M.annulus_patch()
    result = M.certify_ribbon_gluing(a, b, a["boundary_cycles"][0],
                                     b["boundary_cycles"][1])
    assert len(result["remaining_boundary_cycles"]) == 2


def test_unselected_cycle_must_belong_to_patch():
    a = M.disk_patch()
    b = M.disk_patch()
    with pytest.raises(ValueError, match="not a boundary component"):
        M.certify_ribbon_gluing(a, b, ("unknown",), b["boundary_cycles"][0])


def test_selected_cycles_must_have_equal_lengths():
    a = M.disk_patch()
    b = M.annulus_patch()
    with pytest.raises(ValueError, match="equal lengths"):
        M.certify_ribbon_gluing(a, b, a["boundary_cycles"][0],
                                b["boundary_cycles"][0])


def test_core_permutations_are_tagged_to_prevent_name_collisions():
    a = M.disk_patch()
    b = M.disk_patch()
    result = M.certify_ribbon_gluing(a, b, a["boundary_cycles"][0],
                                     b["boundary_cycles"][0])
    alpha = result["ribbon_core_data"]["alpha_disjoint_union"]
    tagged_darts = [tuple(pair[0]) for pair in alpha]
    assert len(tagged_darts) == len(set(tagged_darts))
    assert {dart[0] for dart in tagged_darts} == {"A", "B"}


def test_result_does_not_claim_quotient_rotation_system():
    result = M.verify()["disk_plus_disk"]
    assert "single quotient" in M.verify()["scope"]
