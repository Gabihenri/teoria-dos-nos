import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_427_two_edge_sensitivity.py"
SPEC = importlib.util.spec_from_file_location("ah7427", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


def test_pairwise_perturbation_coverage_and_baseline():
    assert RESULT["vertices"] == 8
    assert RESULT["edges"] == 18
    assert RESULT["candidate_scenarios"] == 612
    assert RESULT["valid_scenarios"] + RESULT["excluded_scenarios"] == 612
    assert RESULT["baseline"]["mst_cost"] == 15
    assert RESULT["baseline"]["mst_count"] == 2
    assert RESULT["baseline"]["secondary_minimum"] == 124
    assert RESULT["selected_baseline_tree_preserved"] <= RESULT["valid_scenarios"]


def test_all_pairwise_solutions_are_valid():
    assert all(value > 0 for value in RESULT["primary_cost_values"])
    assert all(value >= 1 for value in RESULT["primary_mst_count_values"])
    assert RESULT["secondary_tie_scenarios"] >= 0
