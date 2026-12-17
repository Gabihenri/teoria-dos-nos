import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_409_symmetric_depth3_nielsen_search.py"
SPEC = importlib.util.spec_from_file_location("ah7409", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_only_residual_pairs_are_selected():
    result = M.verify(depth_each_side=0)
    assert result["cases_examined"] == 2
    assert {(x["source_tree_index"], x["target_tree_index"]) for x in result["results"]} == {(1, 5), (5, 6)}


def test_zero_depth_has_no_false_positive():
    result = M.verify(depth_each_side=0)
    assert result["paths_found"] == 0
    assert all(x["path"] is None for x in result["results"])
