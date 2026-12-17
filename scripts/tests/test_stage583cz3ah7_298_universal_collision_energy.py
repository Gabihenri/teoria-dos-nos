import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_298_universal_collision_energy.py"
SPEC = importlib.util.spec_from_file_location("ah7298_collision_energy", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

c4_census_4x4 = MODULE.c4_census_4x4
fibre_sizes = MODULE.fibre_sizes
small_identity_check = MODULE.small_identity_check
statistics = MODULE.statistics


def test_exact_identity_holds_for_small_union_maps():
    assert small_identity_check() == 354


def test_universal_inequality_has_a_counterexample():
    result = statistics((1, 3))
    assert result["fibre_sizes"] == (1, 1, 2)
    assert result["deficit"] == 1
    assert result["energy"] == 1
    assert result["excess"] == -1
    assert result["excess"] == result["identity_rhs"]


def test_c4_connected_covering_4x4_census():
    result = c4_census_4x4()
    assert result["ordered_candidates"] == 50625
    assert result["connected_covering_C4_families"] == 30613
    assert result["violations"] == 0
    assert result["equalities"] == 144
    assert result["minimum_excess"] == 0
    assert result["minimum_witness_masks"] == (3, 3, 5, 9)


def test_fibres_can_have_size_two():
    assert fibre_sizes((1, 3)) == (1, 1, 2)
