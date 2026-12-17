import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_337_upper_fibre_decomposition.py"
SPEC = importlib.util.spec_from_file_location("ah7337_decomposition", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


@pytest.fixture(scope="module")
def result():
    return MODULE.enumerate_class()


def test_all_mutation_survivors_have_nine_upper_fibre_members(result):
    assert result["families_examined"] == 36051
    assert result["surviving_families"] == 26
    assert result["upper_fibre_size_distribution"] == {9: 26}


def test_upper_fibre_is_exactly_lifted_internal_cover_family(result):
    assert result["internal_cover_count_distribution"] == {9: 26}
    assert result["fibre_equals_external_slice_lift_of_internal_covers"]
    assert result["no_additional_external_fibre_representatives"]


def test_seven_essential_vertices_leave_two_boundary_covers(result):
    assert result["essential_vertex_count_distribution"] == {7: 26}
    assert result["decomposition_essential_plus_boundary_count"] == {
        "7_essential": 26, "2_boundary_covers": 26
    }


def test_base_witness_fibre_decomposition_is_explicit(result):
    assert result["base_internal_covers"] == list(range(7, 16))
    assert result["base_essential_vertices"] == list(range(8, 15))
    assert result["base_upper_fibre"] == list(range(55, 64))
