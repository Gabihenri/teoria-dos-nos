import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_401_all_graph_tree_maps.py"
SPEC = importlib.util.spec_from_file_location("ah7401", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_all_eight_graph_trees_receive_geometric_maps():
    result = M.verify()
    assert result["graph_tree_count"] == 8
    assert result["all_eight_tree_maps_constructed"]
    assert result["all_118_generator_maps_complete"]


def test_all_relators_vanish_for_every_graph_tree():
    result = M.verify()
    assert result["all_113_relators_vanish_for_each_tree"]
    assert all(item["relators_vanish"] for item in result["tree_records"])


def test_each_tree_reduces_to_five_free_generators():
    result = M.verify()
    assert result["all_presentations_reduce_to_F5"]
    assert all(item["tietze_eliminations"] == 113 for item in result["tree_records"])
    assert all(item["survivor_count"] == 5 for item in result["tree_records"])


def test_surviving_images_generate_the_cellular_free_group():
    result = M.verify()
    assert result["all_survivor_images_generate_cellular_F5"]
    assert all(item["folded_subgroup_graph"]["is_full_rose"] for item in result["tree_records"])


def test_alternate_tree_inverse_is_not_overclaimed():
    result = M.verify()
    assert result["explicit_inverse_for_alternate_trees"] is False
