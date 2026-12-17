import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_315_disconnected_essential_graph.py"
SPEC = importlib.util.spec_from_file_location("ah7315", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_exact_disconnected_essential_graph_witness():
    result = MODULE.witness_certificate()
    assert result["lower_fibre"] == [12, 28]
    assert result["internal_covers"] == [12, 20, 24, 28]
    assert result["essential_vertices"] == [20, 24]
    assert result["essential_edges"] == []
    assert result["essential_components"] == 2
    assert result["upper_fibre_size"] == 4


def test_seeded_9x9_census():
    result = MODULE.randomized_census()
    assert result["admissible_families"] == 9832
    assert result["essential_incidences"] == 23434
    assert result["component_histogram"] == {1: 23223, 2: 211}
    assert result["maximum_essential_cycle_rank"] == 2
