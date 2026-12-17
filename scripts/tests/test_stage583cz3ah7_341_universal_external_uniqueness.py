import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_341_universal_external_uniqueness.py"
SPEC = importlib.util.spec_from_file_location("ah7341_universal_external", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


@pytest.fixture(scope="module")
def result():
    return MODULE.verify()


def test_ah335_and_ah322_have_unique_external_parts_and_private_witnesses(result):
    for key in ("AH.7.335", "AH.7.322"):
        item = result[key]
        assert item["unique_external_part_for_every_representation"]
        assert item["every_designated_generator_has_private_witness"]


def test_unique_minimal_cover_does_not_imply_unique_all_covers(result):
    item = result["AH.7.339_redundant_extra_generator"]
    assert item["minimal_covers"] == (0b011,)
    assert item["covers"] == (0b011, 0b111)
    assert item["every_designated_generator_has_private_witness"]
    assert not item["unique_external_part_for_every_representation"]


def test_ah340_alternative_minimal_cover_breaks_private_witnesses(result):
    item = result["AH.7.340_alternative_minimal_cover"]
    assert item["minimal_covers"] == (0b011, 0b100)
    assert not item["every_designated_generator_has_private_witness"]


def test_exhaustive_equivalence(result):
    assert result["exhaustive_cases"] > 0
