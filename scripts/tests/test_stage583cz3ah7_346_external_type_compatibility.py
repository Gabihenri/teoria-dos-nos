import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_346_external_type_compatibility.py"
SPEC = importlib.util.spec_from_file_location("ah7346_external_compatibility", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_all_twelve_external_pairs_preserve_both_fibres():
    result = MODULE.verify()
    assert result["tested_ordered_external_pairs"] == 12
    assert result["all_lower_fibres_exactly_two"]
    assert result["all_upper_fibres_exactly_nine"]


def test_both_incidence_types_are_compatible():
    result = MODULE.verify()
    assert result["overlap_type_cases"] == 6
    assert result["disjoint_partition_cases"] == 6


def test_external_uniqueness_and_seven_labels_survive():
    result = MODULE.verify()
    assert result["all_external_parts_universally_unique"]
    assert result["all_cases_have_seven_distinct_nonempty_labels"]


def test_scope_does_not_claim_geometric_realizability():
    assert "not a geometric realization theorem" in MODULE.verify()["scope"]
