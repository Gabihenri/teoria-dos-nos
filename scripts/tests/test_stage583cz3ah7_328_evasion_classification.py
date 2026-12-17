import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_328_evasion_classification.py"
SPEC = importlib.util.spec_from_file_location("ah7328_evasion", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_all_evasion_vectors_are_enumerated():
    result = MODULE.verify_evasion_classification()
    assert result["distinct_evasion_vectors"] == 8
    assert result["three_column_assignments_examined"] == 512


def test_actual_blocker_sets_reconstruct_five_labels():
    result = MODULE.verify_evasion_classification()
    assert result["actual_blocker_sets_by_element"] == {
        "8": [10], "9": [8, 9], "10": [8]
    }
    assert result["actual_distinct_residual_labels"] == 5


def test_six_distinct_rows_are_possible_without_fiber_constraints():
    result = MODULE.verify_evasion_classification()
    assert result["maximum_distinct_rows_over_all_assignments"] == 6
    assert result["six_distinct_rows_are_combinatorially_possible"]
    assert not result["fiber_constraints_included"]
