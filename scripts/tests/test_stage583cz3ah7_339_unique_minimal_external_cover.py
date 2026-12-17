import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_339_unique_minimal_external_cover.py"
SPEC = importlib.util.spec_from_file_location("ah7339_unique_minimal", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


@pytest.fixture(scope="module")
def result():
    return MODULE.verify()


def test_ah322_and_ah335_have_unique_full_and_minimal_covers(result):
    for name in ("AH.7.322", "AH.7.335"):
        assert result[name]["unique_all_covers"]
        assert result[name]["unique_minimal_cover"]


def test_redundant_admissible_generator_breaks_only_full_uniqueness(result):
    case = result["redundant_extra_generator"]
    assert not case["unique_all_covers"]
    assert case["unique_minimal_cover"]
    assert case["all_covers"] == (0b011, 0b111)
    assert case["minimal_covers"] == (0b011,)


def test_alternative_minimal_cover_breaks_private_witness_condition(result):
    case = result["alternative_minimal_cover"]
    assert not case["unique_minimal_cover"]
    assert not case["private_witness_condition"]


def test_private_witness_characterization_exhaustively_on_three_elements(result):
    assert result["exhaustive_private_witness_cases"] > 0
