import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_421_lexicographic_mst_selection.py"
SPEC = importlib.util.spec_from_file_location("ah7421", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


def test_secondary_cycle_objective_selects_the_2_3_tree():
    assert RESULT["primary_minimum_cost"] == 15
    assert RESULT["primary_minimizers"] == 2
    assert RESULT["selected_tree_contains_2_3"]
    assert not RESULT["selected_tree_contains_0_1"]
    assert RESULT["selected_secondary_cost"] == 124
    assert RESULT["other_mst_secondary_cost"] == 132
    assert RESULT["secondary_improvement"] == 8
    assert RESULT["selection_unique_under_secondary_objective"]


def test_primary_optimality_is_preserved_and_max_cycle_ties():
    assert RESULT["selected_max_cycle_cost"] == 16
    assert RESULT["other_max_cycle_cost"] == 16
