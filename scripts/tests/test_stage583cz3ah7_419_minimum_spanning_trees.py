import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_419_minimum_spanning_trees.py"
SPEC = importlib.util.spec_from_file_location("ah7419", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


def test_exhaustive_weighted_spanning_tree_search():
    assert RESULT["vertices"] == 8
    assert RESULT["edges"] == 18
    assert RESULT["spanning_trees_exhaustively_examined"] > 0
    assert RESULT["all_7_edge_subsets_examined"] == 31824
    assert RESULT["exhaustive_minimum_certified"]
    assert RESULT["minimum_spanning_tree_cost"] <= RESULT["rooted_atlas_tree_cost"]


def test_mst_edge_classification_is_complete():
    assert RESULT["minimum_spanning_tree_count"] >= 1
    assert (
        len(RESULT["mandatory_mst_edges"])
        + len(RESULT["optional_mst_edges"])
        + len(RESULT["excluded_from_all_msts"])
        == 18
    )
    assert sum(item["occurrences"] for item in RESULT["edge_frequencies"]) == (
        7 * RESULT["minimum_spanning_tree_count"]
    )
