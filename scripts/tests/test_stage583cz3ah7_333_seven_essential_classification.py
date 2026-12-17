import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_333_seven_essential_classification.py"
SPEC = importlib.util.spec_from_file_location("ah7333_seven", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

classify_seven_essential_case = MODULE.classify_seven_essential_case


def test_exactly_six_incidence_patterns_have_seven_essentials():
    result = classify_seven_essential_case()
    assert result["all_incidence_assignments_examined"] == 343
    assert result["assignments_with_seven_essential_subsets"] == 6
    assert len(result["exact_incidence_patterns"]) == 6


def test_all_seven_essential_labels_are_distinct():
    result = classify_seven_essential_case()
    assert result["maximum_distinct_labels"] == 7
    assert result["all_seven_labels_distinct"]
    assert result["distinct_label_distribution"] == {"7": 6}


def test_only_singleton_incidence_permutations_occur():
    result = classify_seven_essential_case()
    expected = {
        (1, 2, 4), (1, 4, 2), (2, 1, 4),
        (2, 4, 1), (4, 1, 2), (4, 2, 1),
    }
    assert {tuple(p) for p in result["exact_incidence_patterns"]} == expected
