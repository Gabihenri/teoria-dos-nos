import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_411_nielsen_path_coherence.py"
SPEC = importlib.util.spec_from_file_location("ah7411", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_all_composable_paths_are_exact_and_coherent():
    result = M.verify()
    assert result["directed_edges"] == 18
    assert result["composed_paths_examined"] > result["directed_edges"]
    assert result["all_routes_agree_exactly"]


def test_multiple_routes_are_compared():
    result = M.verify()
    assert result["pairs_with_multiple_routes"] > 0
    assert all(pair["unique_endpoint_tuple"] for pair in result["pairs"])


def test_all_canonical_edge_maps_are_exposed_for_cycle_replay():
    result = M.verify()
    assert len(result["edge_maps"]) == 18
    assert all(edge["move_count"] == len(edge["path"]) for edge in result["edge_maps"])
    assert all(len(edge["source_words"]) == 5 for edge in result["edge_maps"])
    assert all(len(edge["target_words"]) == 5 for edge in result["edge_maps"])
