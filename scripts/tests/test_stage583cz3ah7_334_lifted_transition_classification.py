import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_334_lifted_transition_classification.py"
SPEC = importlib.util.spec_from_file_location("ah7334_lift", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

verify_lifted_transition_classification = MODULE.verify_lifted_transition_classification
enumerate_lifted_transitions = MODULE.enumerate_lifted_transitions


def test_only_one_full_family_transition_satisfies_all_constraints():
    result = verify_lifted_transition_classification()
    assert result["admissible_lifted_transitions_found"] == 1
    candidate = result["candidate"]
    assert candidate["internal_mask"] == 900
    assert candidate["toggle_index_zero_based"] == 2
    assert candidate["external_slice_mask"] == 40


def test_lifted_transition_has_six_essential_choices_and_five_labels():
    candidate = verify_lifted_transition_classification()["candidate"]
    assert candidate["essential_count"] == 6
    assert candidate["distinct_residual_labels"] == 5
    assert sum(1 for item in candidate["labels"] if item["residual_label"] == 0) == 2


def test_lower_fibre_and_external_slice_are_unique():
    candidate = verify_lifted_transition_classification()["candidate"]
    assert candidate["lower_fibre"] == [896, 900]
    assert candidate["matching_external_slices"] == [40]
    assert candidate["lower_union"] == 942
    assert candidate["upper_union"] == 1022
