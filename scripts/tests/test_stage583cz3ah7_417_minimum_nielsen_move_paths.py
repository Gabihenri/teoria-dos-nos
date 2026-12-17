import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_417_minimum_nielsen_move_paths.py"
SPEC = importlib.util.spec_from_file_location("ah7417", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


def test_all_ordered_pairs_have_exact_minimum_graph_paths():
    assert RESULT["objects"] == 8
    assert RESULT["undirected_exchange_edges"] == 18
    assert RESULT["ordered_nonidentity_pairs"] == 56
    assert RESULT["shortest_paths_verified"] == 56
    assert RESULT["forward_and_inverse_replays"] == 112
    assert RESULT["all_shortest_paths_exact"]
    assert RESULT["all_inverse_paths_exact"]


def test_weighted_shortest_paths_never_exceed_rooted_tree_paths():
    assert RESULT["all_shortest_costs_le_spanning_tree_path_costs"]
    assert RESULT["sum_shortest_move_costs"] <= RESULT["spanning_tree_path_move_costs"]
    assert 0 <= RESULT["pairs_improved_over_spanning_tree_path"] <= 56
