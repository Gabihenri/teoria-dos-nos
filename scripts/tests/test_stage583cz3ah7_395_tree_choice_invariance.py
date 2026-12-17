import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_395_tree_choice_invariance.py"
SPEC = importlib.util.spec_from_file_location("ah7395", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_all_maximal_trees_of_the_gluing_graph_are_enumerated():
    result = M.verify()
    assert result["graph_spanning_tree_count"] >= 2
    assert result["verified_tree_configurations"] == result["graph_spanning_tree_count"]


def test_every_maximal_tree_presentation_reduces_to_free_group_rank_five():
    result = M.verify()
    assert result["all_tree_presentations_reduce_to_F5"]
    assert result["stable_letter_counts"] == [2]
    assert result["tietze_eliminations"] == [113]


def test_presentation_sizes_are_invariant_under_maximal_tree_choice():
    result = M.verify()
    assert result["original_presentation_generators"] == [118]
    assert result["original_presentation_relators"] == [113]


def test_canonical_full_map_and_inverse_remain_certified():
    result = M.verify()
    assert result["canonical_full_map_and_inverse_verified"]


def test_quotient_surface_and_free_rank_remain_fixed():
    result = M.verify()
    assert result["quotient"] == {
        "classification": {"type": "orientable", "genus": 2},
        "boundary_components": 2,
        "cellular_free_rank": 5,
    }
