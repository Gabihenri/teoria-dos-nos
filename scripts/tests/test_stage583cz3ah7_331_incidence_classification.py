import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_331_incidence_classification.py"
SPEC = importlib.util.spec_from_file_location("ah7331_incidence", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

classify_incidence_triples = MODULE.classify_incidence_triples


def test_all_343_incidence_assignments_are_classified():
    result = classify_incidence_triples()
    assert result["all_incidence_assignments_examined"] == 343
    assert result["assignments_with_exactly_six_essential_subsets"] == 90


def test_six_essential_subsets_have_at_most_five_labels():
    result = classify_incidence_triples()
    assert result["maximum_distinct_residual_labels"] == 5
    assert not result["six_distinct_labels_possible"]
    assert result["distinct_label_distribution"] == {
        "3": 36, "4": 18, "5": 36
    }


def test_ah7322_incidence_is_recovered():
    result = classify_incidence_triples()
    assert result["ah7322_incidence_masks"] == [4, 3, 1]
    assert result["ah7322_distinct_labels"] == 5
