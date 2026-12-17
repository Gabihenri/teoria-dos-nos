import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_391_graph_surface_whitehead_audit.py"
SPEC = importlib.util.spec_from_file_location("ah7391", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_triangle_annuli_presentations_have_explicit_whitehead_path():
    result = M.verify()
    audit = result["three_annuli_triangle_cycle"]
    assert audit["status"] == "two_move_whitehead_path_found"
    assert audit["common_classes"] > 0
    assert audit["witnesses"]


def test_each_triangle_witness_reaches_same_cyclic_class():
    result = M.verify()["three_annuli_triangle_cycle"]
    for witness in result["witnesses"]:
        common = tuple(witness["common_cyclic_class"])
        assert M.AH390.cyclic_class(witness["left_move"]["image_word"]) == common
        assert M.AH390.cyclic_class(witness["right_move"]["image_word"]) == common


def test_four_pants_result_does_not_overclaim_free_group_basis_map():
    result = M.verify()["four_pants_two_cycle_graph"]
    if result["status"] == "same_free_group_rank_no_relator_basis_certificate":
        assert result["certificate"] is None
        assert result["scope"].startswith("abstract free groups")
    else:
        assert result["status"] == "two_move_whitehead_path_found"
        assert result["witnesses"]


def test_signature_mismatch_is_reported_without_false_certificate():
    left = {"generator_count": 3, "relator_count": 0, "relators": []}
    right = {"generator_count": 4, "relator_count": 0, "relators": []}
    result = M._signature_audit(left, right)
    assert result["status"] == "different_generator_counts"
    assert result["certificate"] is None
