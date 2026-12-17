import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_345_external_residual_pair_types.py"
SPEC = importlib.util.spec_from_file_location("ah7345_pair_types", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_complete_pair_classification_has_twelve_cases():
    result = MODULE.verify()
    assert result["admissible_ordered_pairs"] == 12


def test_two_incidence_types_have_six_cases_each():
    result = MODULE.verify()
    assert result["overlap_type_count"] == 6
    assert result["disjoint_partition_type_count"] == 6


def test_ah335_is_the_overlapping_type_with_private_points():
    result = MODULE.verify()
    assert result["AH335_type"] == "overlap"
    assert result["AH335_restricted_external_sets"] == {
        "B5": [1, 2],
        "B6": [1, 3],
        "common_residual": [1],
        "private_B5": [2],
        "private_B6": [3],
    }


def test_every_pair_has_two_private_residual_points():
    for _, _, _, private_a, private_b, _ in MODULE.classify_pairs():
        assert private_a
        assert private_b
        assert not (private_a & private_b)
