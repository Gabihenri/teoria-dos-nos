import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_424_relabeling_invariance.py"
SPEC = importlib.util.spec_from_file_location("ah7424", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


def test_all_vertex_relabelings_preserve_mst_hierarchy():
    assert RESULT["vertices"] == 8
    assert RESULT["edges"] == 18
    assert RESULT["vertex_permutations_exhaustively_examined"] == 40320
    assert RESULT["primary_mst_cost_invariant"] == 15
    assert RESULT["number_of_primary_msts_invariant"] == 2
    assert RESULT["secondary_scores_invariant"] == [124, 132]
    assert RESULT["unique_secondary_minimum_invariant"] == 124
    assert RESULT["all_relabelings_passed"]


def test_selected_tree_transforms_equivariantly():
    assert RESULT["selected_tree_equivariance_checks"] == 40320
