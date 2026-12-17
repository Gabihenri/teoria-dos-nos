import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_340_lower_fibre_private_witness_counterexample.py"
SPEC = importlib.util.spec_from_file_location("ah7340_counterexample", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


@pytest.fixture(scope="module")
def result():
    return MODULE.verify()


def test_exact_two_member_lower_fibre_and_seven_essential_labels(result):
    assert result["lower_fibre"] == (7, 15)
    assert result["lower_fibre_is_exactly_two_member"]
    assert len(result["essential_vertices"]) == 7
    assert result["essential_component"] == list(range(8, 15))
    assert len(result["seven_distinct_nonempty_labels"]) == 7


def test_designated_external_cover_is_not_uniquely_minimal(result):
    assert result["admissible_external_indices_zero_based"] == [4, 5, 6]
    assert result["minimal_external_covers_local_masks"] == [3, 4]
    assert result["designated_cover_private_witnesses"] == {"5": 0, "6": 0}


def test_global_overlap_conditions_are_preserved(result):
    assert result["generator_overlap_graph_connected"]
    assert result["maximum_pair_intersection_at_least_two"]


def test_counterexample_reproduces_upper_union(result):
    assert result["upper_union"] == 511
    assert result["residual"] == 448
