import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_311_six_generator_essential_cycle.py"
SPEC = importlib.util.spec_from_file_location("ah7311", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_six_generator_witness_is_admissible_and_has_unique_slice():
    result = MODULE.verify()
    assert len(result["generators_masks"]) == 6
    assert result["Y_fibre_masks"] == [19, 23]
    assert result["unique_external_slice_mask"] == 8
    assert result["Z_fibre_size"] == 12


def test_essential_exchange_graph_is_a_four_cycle():
    result = MODULE.verify()
    assert result["essential_masks"] == [4, 5, 6, 7]
    assert result["essential_edges"] == [
        (4, 5), (4, 6), (5, 7), (6, 7)
    ]
    assert result["essential_cycle"] == [4, 5, 7, 6, 4]


def test_global_collision_energy_identity_values():
    result = MODULE.verify()
    assert result["double_fibre_count"] == 4
    assert result["large_fibre_capacity_P"] == 492
    assert result["P_minus_D"] == 488
