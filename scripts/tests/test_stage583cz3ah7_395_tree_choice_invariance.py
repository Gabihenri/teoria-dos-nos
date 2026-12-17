import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_395_tree_choice_invariance.py"
SPEC = importlib.util.spec_from_file_location("ah7395", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_all_graph_and_local_tree_choices_are_covered():
    result = M.verify()
    assert result["graph_spanning_tree_count"] >= 2
    assert result["total_tree_choice_configurations"] == result["verified_configurations"]
    assert result["total_tree_choice_configurations"] >= 16


def test_every_choice_preserves_all_relations_and_generates_cellular_f5():
    result = M.verify()
    assert result["all_relators_vanish_in_every_configuration"]
    assert result["surviving_generators_generate_cellular_F5_in_every_configuration"]


def test_tietze_reduction_counts_are_invariant():
    result = M.verify()
    assert result["original_presentation_generators"] == [118]
    assert result["original_presentation_relators"] == [113]
    assert result["tietze_eliminations"] == [113]


def test_quotient_surface_and_free_rank_remain_fixed():
    result = M.verify()
    assert result["quotient"] == {
        "classification": {"type": "orientable", "genus": 2},
        "boundary_components": 2,
        "cellular_free_rank": 5,
    }
