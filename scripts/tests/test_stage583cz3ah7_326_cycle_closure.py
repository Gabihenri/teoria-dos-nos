import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_326_cycle_closure.py"
SPEC = importlib.util.spec_from_file_location("ah7326_cycles", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_all_simple_cycles_have_elementwise_entry_exit_balance():
    result = MODULE.verify_cycle_closure()
    assert result["simple_cycle_count"] == 3
    assert result["all_cycle_element_entries_equal_exits"]


def test_two_square_faces_are_path_independent():
    result = MODULE.verify_cycle_closure()
    assert len(result["square_path_independence"]) == 2
    assert all(row["both_paths_agree"] for row in result["square_path_independence"])


def test_cycle_rank_and_edge_support():
    result = MODULE.verify_cycle_closure()
    assert result["cycle_rank"] == 2
    assert result["all_edge_label_changes_supported_by_toggled_generator"]


def test_original_five_label_witness_is_preserved():
    assert MODULE.verify_cycle_closure()["five_label_witness_preserved"]
