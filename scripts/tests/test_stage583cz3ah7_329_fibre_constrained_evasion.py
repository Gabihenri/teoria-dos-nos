import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_329_fibre_constrained_evasion.py"
SPEC = importlib.util.spec_from_file_location("ah7329_fibre_evasion", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_fibre_constraints_reduce_blocker_universe_to_six():
    result = MODULE.verify_fibre_constrained_evasion()
    assert result["admissible_blocker_sets"] == [
        [8], [10], [8, 9], [8, 10], [9, 10], [8, 9, 10]
    ]


def test_all_216_assignments_have_at_most_five_distinct_labels():
    result = MODULE.verify_fibre_constrained_evasion()
    assert result["ordered_three_element_assignments_examined"] == 216
    assert result["maximum_distinct_labels"] == 5
    assert result["distinct_label_count_distribution"] == {
        "2": 6, "3": 66, "4": 90, "5": 54
    }


def test_original_witness_attains_the_constrained_maximum():
    result = MODULE.verify_fibre_constrained_evasion()
    assert result["actual_blockers"] == {
        "8": [10], "9": [8, 9], "10": [8]
    }
    assert result["actual_witness_distinct_labels"] == 5
