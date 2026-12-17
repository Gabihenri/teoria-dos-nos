import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_390_one_step_whitehead_orbit.py"
SPEC = importlib.util.spec_from_file_location("ah7390", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_one_step_orbit_audit_is_bounded_and_reproducible():
    result = M.verify()
    assert result["rank"] == 6
    assert result["cyclic_length"] == 12
    assert result["type_ii_moves_checked_per_relator"] == 12288
    assert result["type_i_signed_permutations_checked_per_relator"] == 46080
    assert result["common_one_step_classes"] == 7
    assert result["one_step_connection_found"]
    assert len(result["two_move_witnesses"]) == 7
    for witness in result["two_move_witnesses"]:
        common = tuple(witness["common_cyclic_class"])
        assert M.cyclic_class(witness["geometric_move"]["image_word"]) == common
        assert M.cyclic_class(witness["graph_of_spaces_move"]["image_word"]) == common


def test_cyclic_class_identifies_rotation_and_inverse():
    word = (1, 2, -1, -2)
    assert M.cyclic_class(word) == M.cyclic_class((2, -1, -2, 1))
    assert M.cyclic_class(word) == M.cyclic_class(M.inverse_word(word))


def test_type_ii_rejects_invalid_multiplier_subset():
    with pytest.raises(ValueError, match="contain multiplier"):
        M.type_ii_whitehead((1, 2, -1, -2), 1, {2})


def test_type_ii_rejects_inverse_multiplier_in_subset():
    with pytest.raises(ValueError, match="exclude its inverse"):
        M.type_ii_whitehead((1, 2, -1, -2), 1, {1, -1})


def test_free_and_cyclic_reduction():
    assert M.cyclic_reduce((3, 1, 2, -2, -1, -3)) == ()
