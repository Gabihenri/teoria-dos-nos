import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_314_branched_multicycle_witnesses.py"
SPEC = importlib.util.spec_from_file_location("ah7314", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_branched_essential_graph_and_non_12_upper_fibre():
    result = MODULE.verify()["branched_unicyclic"]
    assert result["essential_vertices"] == [4, 6, 20, 36, 52]
    assert result["essential_degrees"] == {4: 3, 6: 1, 20: 2, 36: 2, 52: 2}
    assert result["essential_cycle_rank"] == 1
    assert result["upper_fibre_size"] == 11
    assert result["P_minus_D"] == 2696


def test_two_cycles_sharing_an_edge():
    result = MODULE.verify()["two_cycles_shared_edge"]
    assert result["essential_vertices"] == [1, 3, 5, 7, 33, 35]
    assert result["essential_cycle_rank"] == 2
    assert result["essential_degrees"] == {1: 3, 3: 3, 5: 2, 7: 2, 33: 2, 35: 2}
    assert result["upper_fibre_size"] == 10
    assert result["P_minus_D"] == 3081
