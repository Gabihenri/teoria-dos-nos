import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_336_fibre_mutation_search.py"
SPEC = importlib.util.spec_from_file_location("ah7336_search", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_neighbourhood_is_exhaustive_and_reproducible():
    result = MODULE.enumerate_neighbourhood()
    assert result["candidate_families_examined"] == 36051
    assert result["families_preserving_all_other_checked_conditions"] == 26


def test_no_ten_member_upper_fibre_within_radius_three():
    result = MODULE.enumerate_neighbourhood()
    assert result["ten_member_upper_fibre_found"] is False
    assert result["upper_fibre_size_distribution_among_preserving_families"] == {"9": 26}


def test_all_seven_label_conditions_are_preserved_in_survivors():
    result = MODULE.enumerate_neighbourhood()
    assert result["preserving_families_by_radius"] == {
        "0": 1, "1": 2, "2": 13, "3": 10
    }
    assert all(item["upper_fibre_size"] == 9 for item in result["examples"])
