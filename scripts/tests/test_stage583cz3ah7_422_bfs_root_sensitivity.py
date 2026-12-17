import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_422_bfs_root_sensitivity.py"
SPEC = importlib.util.spec_from_file_location("ah7422", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


def test_bfs_is_recomputed_from_every_vertex():
    assert RESULT["vertices"] == 8
    assert RESULT["edges"] == 18
    assert RESULT["roots_examined"] == 8
    assert RESULT["all_roots_span"]
    assert len(RESULT["root_profiles"]) == 8


def test_root_profiles_are_complete_and_reproducible():
    for row in RESULT["root_profiles"]:
        assert len(row["tree_edges"]) == 7
        assert row["chord_count"] == 11
        assert row["tree_cost"] > 0
        assert row["cycle_score"] > 0
        assert len(row["cycles"]) == 11
    assert RESULT["distinct_bfs_trees"] >= 1
    assert RESULT["minimum_bfs_tree_cost"] == min(
        row["tree_cost"] for row in RESULT["root_profiles"]
    )
