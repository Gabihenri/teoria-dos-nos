import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_330_three_cube_relaxation.py"
SPEC = importlib.util.spec_from_file_location("ah7330_three_cube", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

verify_three_cube_relaxation = MODULE.verify_three_cube_relaxation


def test_exhaustive_pair_and_assignment_counts():
    result = verify_three_cube_relaxation()
    assert result["nonempty_lower_cover_families_and_toggle_families_with_six_essentials"] == 224
    assert result["pairs_with_at_least_one_admissible_blocker"] == 182
    assert result["ordered_three_element_blocker_assignments"] == 23378


def test_relaxed_model_does_not_exclude_six_labels():
    result = verify_three_cube_relaxation()
    assert result["maximum_distinct_labels"] == 6
    assert result["six_labels_possible_in_relaxation"]
    assert result["distinct_label_count_distribution"] == {
        "1": 14, "2": 1416, "3": 8712, "4": 9264, "5": 3600, "6": 372
    }


def test_explicit_six_label_counterexample():
    result = verify_three_cube_relaxation()
    example = result["explicit_relaxed_counterexample"]
    assert example["lower_cover_family_vertices"] == [3]
    assert example["essential_vertices"] == [0, 1, 2, 4, 5, 7]
    assert example["blocker_triple"] == [1, 2, 6]
    assert len({tuple(row) for row in example["row_patterns"]}) == 6
