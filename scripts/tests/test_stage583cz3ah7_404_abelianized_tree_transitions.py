import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_404_abelianized_tree_transitions.py"
SPEC = importlib.util.spec_from_file_location("ah7404", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_exact_integer_determinant():
    assert M._determinant([[1, 2], [3, 4]]) == -2
    assert M._determinant([[0, 1], [1, 0]]) == -1
    assert M._determinant([[1, 2], [2, 4]]) == 0


def test_each_tree_survivor_tuple_is_unimodular_after_abelianization():
    result = M.verify()
    assert result["tree_count"] == 8
    assert result["all_eight_abelianization_matrices_unimodular"]
    assert all(
        abs(item["abelianization_determinant"]) == 1
        for item in result["tree_abelianization_data"].values()
    )


def test_all_eighteen_adjacent_transitions_are_recorded():
    result = M.verify()
    assert result["exchange_count"] == 18
    assert result["all_18_adjacent_transitions_have_two_unimodular_sides"]
    assert len(result["adjacent_transition_data"]) == 18


def test_scope_does_not_overclaim_nielsen_equivalence():
    result = M.verify()
    assert "does not provide a nonabelian inverse" in result["scope"]
