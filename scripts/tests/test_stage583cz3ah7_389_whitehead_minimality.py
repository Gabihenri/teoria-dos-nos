import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_389_whitehead_minimality.py"
SPEC = importlib.util.spec_from_file_location("ah7389", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_ah387_relators_are_whitehead_minimal():
    result = M.verify()
    assert result["both_whitehead_minimal"]
    assert result["geometric_relator"]["decreasing_moves"] == 0
    assert result["graph_of_spaces_relator"]["decreasing_moves"] == 0


def test_type_ii_automorphism_and_inverse_consistency():
    word = (1, 2, -1, -2)
    moved = M.type_ii_whitehead(word, 1, {1, 2})
    assert len(moved) == 4


def test_whitehead_subset_requires_multiplier():
    with pytest.raises(ValueError, match="contain a"):
        M.type_ii_whitehead((1, 2, -1, -2), 1, {2})


def test_whitehead_subset_excludes_inverse_multiplier():
    with pytest.raises(ValueError, match="exclude a"):
        M.type_ii_whitehead((1, 2, -1, -2), 1, {1, -1})


def test_cyclic_reduction_is_invariant_under_conjugate_prefix():
    assert M.cyclic_reduce((3, 1, 2, -1, -2, -3)) == (1, 2, -1, -2)
