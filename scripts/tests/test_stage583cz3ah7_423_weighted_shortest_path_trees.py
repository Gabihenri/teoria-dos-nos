import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_423_weighted_shortest_path_trees.py"
SPEC = importlib.util.spec_from_file_location("ah7423", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


def test_dijkstra_tree_from_every_root_spans_graph():
    assert RESULT["vertices"] == 8
    assert RESULT["edges"] == 18
    assert RESULT["roots_examined"] == 8
    assert RESULT["all_roots_span"]
    for row in RESULT["root_profiles"]:
        assert len(row["tree_edges"]) == 7
        assert row["chord_count"] == 11
        assert len(row["root_distances"]) == 8


def test_dijkstra_profiles_are_deterministic_and_complete():
    assert 1 <= RESULT["distinct_shortest_path_trees"] <= 8
    assert RESULT["minimum_tree_cost_among_rooted_shortest_path_trees"] == min(
        row["tree_cost"] for row in RESULT["root_profiles"]
    )
    assert RESULT["minimum_cycle_score_among_rooted_shortest_path_trees"] == min(
        row["cycle_score"] for row in RESULT["root_profiles"]
    )
