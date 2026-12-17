import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_304_hall_slack.py"
SPEC = importlib.util.spec_from_file_location("ah7304_hall", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_hall_slack_on_explicit_5x5_witness():
    fibres = MODULE.fibres_of((1, 3, 5, 9, 19))
    result = MODULE.hall_slacks(fibres)
    assert result["D"] == 7
    assert result["P"] == 12
    assert result["minimum_slack"] == 1
    assert result["minimum_subsets"] == [96]
    assert result["tight_subset_count"] == 0


def test_hall_slack_no_double_vertices():
    assert MODULE.hall_slacks({0: [0], 1: [1]})["minimum_slack"] is None


def test_hall_slack_counts_capacity_only_for_neighbours():
    # Y=1 is contained in Z=3; Y=4 is not. Z has n=4, hence capacity 3.
    fibres = {1: [0, 1], 3: [2, 3, 4, 5], 4: [6, 7]}
    result = MODULE.hall_slacks(fibres)
    assert result["D"] == 2
    assert result["P"] == 3
    assert result["minimum_slack"] == -1
