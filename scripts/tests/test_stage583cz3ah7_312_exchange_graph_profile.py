import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_312_exchange_graph_profile.py"
SPEC = importlib.util.spec_from_file_location("ah7312", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_full_exchange_graph_profile():
    result = MODULE.verify()
    assert result["full_exchange_vertices"] == 12
    assert result["full_exchange_edges"] == 20
    assert result["full_exchange_degree_histogram"] == {3: 8, 4: 4}
    assert result["full_exchange_cycle_rank"] == 9


def test_essential_cycle_is_induced_c4():
    result = MODULE.verify()
    assert result["essential_vertices"] == [4, 5, 6, 7]
    assert result["essential_edges"] == [(4, 5), (4, 6), (5, 7), (6, 7)]
    assert result["essential_degree_histogram"] == {2: 4}
    assert result["essential_cycle_rank"] == 1


def test_upper_fibre_and_global_energy():
    result = MODULE.verify()
    assert result["upper_fibre_representatives"] == list(range(12, 16)) + list(range(24, 32))
    assert result["fibre_size_histogram"] == {1: 8, 2: 4, 4: 1, 12: 1, 16: 2}
    assert (result["D"], result["P"], result["P_minus_D"]) == (4, 492, 488)
