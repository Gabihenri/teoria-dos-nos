import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_332_symbolic_case_proof.py"
SPEC = importlib.util.spec_from_file_location("ah7332_symbolic", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

verify_symbolic_case_classification = MODULE.verify_symbolic_case_classification


def test_six_canonical_cases_have_at_most_five_labels():
    result = verify_symbolic_case_classification()
    assert result["maximum_distinct_labels"] == 5
    assert {
        key: value["distinct_labels"]
        for key, value in result["third_incidence_cases"].items()
    } == {"1": 3, "2": 3, "3": 3, "5": 5, "6": 5, "7": 4}


def test_count_of_incidence_configurations_is_exact():
    result = verify_symbolic_case_classification()
    assert result["ordered_assignments_per_cover_pair"] == 30
    assert result["possible_unique_cover_pairs"] == 3
    assert result["total_six_essential_incidence_assignments"] == 90


def test_rows_match_explicit_case_table():
    result = verify_symbolic_case_classification()
    assert result["third_incidence_cases"]["5"]["row_labels"] == [7, 2, 5, 3, 2, 1]
    assert result["third_incidence_cases"]["6"]["row_labels"] == [7, 6, 1, 3, 2, 1]
