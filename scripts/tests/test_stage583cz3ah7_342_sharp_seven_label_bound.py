import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_342_sharp_seven_label_bound.py"
SPEC = importlib.util.spec_from_file_location("ah7342_sharp_bound", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


@pytest.fixture(scope="module")
def result():
    return MODULE.verify()


def test_exact_lower_and_upper_fibres(result):
    assert result["lower_fibre"] == (7, 15)
    assert result["upper_fibre"] == tuple(range(55, 64))


def test_universal_external_uniqueness_and_private_witnesses(result):
    assert result["admissible_external_indices_zero_based"] == (4, 5)
    assert result["all_external_uniqueness_conditions"]
    assert result["private_witnesses_one_based"] == {"5": [8], "6": [9]}


def test_seven_label_bound_is_attained(result):
    assert result["distinct_labels"] == 7
    assert result["upper_bound"] == 7
    assert result["bound_is_attained"]


def test_both_relevant_graphs_are_connected(result):
    assert result["essential_graph_connected"]
    assert result["generator_overlap_graph_connected"]
