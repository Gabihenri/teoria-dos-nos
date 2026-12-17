import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_418_fundamental_cycle_cost_profile.py"
SPEC = importlib.util.spec_from_file_location("ah7418", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


def test_every_fundamental_cycle_has_exact_tree_chord_and_shortest_transports():
    assert RESULT["vertices"] == 8
    assert RESULT["exchange_edges"] == 18
    assert RESULT["fundamental_cycles"] == 11
    assert RESULT["cycle_space_dimension"] == 11
    assert RESULT["all_fundamental_cycles_analyzed"]
    assert RESULT["all_tree_chord_and_shortest_replays_exact"]


def test_cycle_cost_comparison_is_complete():
    assert (
        RESULT["tree_cheaper_count"]
        + RESULT["chord_cheaper_count"]
        + RESULT["equal_cost_count"]
        == 11
    )
    assert RESULT["sum_global_shortest_moves"] <= RESULT["sum_tree_alternative_moves"]
    assert RESULT["sum_global_shortest_moves"] <= RESULT["sum_chord_direct_moves"]
