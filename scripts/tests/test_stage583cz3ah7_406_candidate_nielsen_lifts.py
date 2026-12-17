import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_406_candidate_nielsen_lifts.py"
SPEC = importlib.util.spec_from_file_location("ah7406", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_free_reduction_and_inverse():
    assert M._reduce((1, 2, -2, -1)) == ()
    assert M._inverse((1, 2, -3)) == (3, -2, -1)


def test_inverse_elementary_addition_is_nielsen_move():
    words = [(1,), (2,)]
    result = M._apply_inverse_row_operation_to_words(
        words, {"kind": "add", "target": 0, "source": 1, "multiple": 3}
    )
    assert result == [(1, -2, -2, -2), (2,)]


def test_all_candidate_lifts_reproduce_abelianizations():
    result = M.verify()
    assert result["adjacent_transition_count"] == 18
    assert result["all_candidate_lifts_reproduce_target_abelianization"]
    assert len(result["transitions"]) == 18


def test_word_level_matches_are_not_assumed():
    result = M.verify()
    for item in result["transitions"]:
        assert item["coordinatewise_exact_match_count"] == sum(
            item["coordinatewise_free_word_equalities"]
        )
