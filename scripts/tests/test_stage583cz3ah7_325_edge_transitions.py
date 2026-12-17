import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_325_edge_transitions.py"
SPEC = importlib.util.spec_from_file_location("ah7325_edges", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_every_edge_transition_is_exactly_generator_removal():
    result = MODULE.verify_edge_transitions()
    assert result["edge_count"] == 7
    assert result["all_transitions_exactly_remove_toggled_generator_part"]


def test_no_edge_toggles_the_redundant_generator():
    result = MODULE.verify_edge_transitions()
    assert all(row["toggled_generator_index_1_based"] != 3 for row in result["transitions"])


def test_residual_label_does_not_increase_when_adding_optional_generator():
    for row in MODULE.verify_edge_transitions()["transitions"]:
        assert set(row["lower_label"]).issubset(row["upper_label"])
        assert set(row["removed_part"]).issubset(row["generator"])
