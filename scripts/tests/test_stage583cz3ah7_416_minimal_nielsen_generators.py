import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_416_minimal_nielsen_generators.py"
SPEC = importlib.util.spec_from_file_location("ah7416", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


def test_spanning_tree_generators_attain_connectivity_lower_bound():
    assert RESULT["objects"] == 8
    assert RESULT["selected_tree_generators"] == 7
    assert RESULT["connectivity_lower_bound"] == 7
    assert RESULT["generator_set_is_minimal_by_connectivity"]


def test_every_exchange_edge_is_generated_in_both_directions():
    assert RESULT["available_exchange_edges"] == 18
    assert RESULT["edge_maps_generated"] == 18
    assert RESULT["directed_transport_checks"] == 36
    assert RESULT["all_selected_generators_and_inverses_exact"]
    assert RESULT["all_edge_maps_generated_in_both_directions"]
