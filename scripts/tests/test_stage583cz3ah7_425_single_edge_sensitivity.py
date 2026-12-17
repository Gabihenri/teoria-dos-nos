import importlib.util
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_425_single_edge_sensitivity.py"
SPEC = importlib.util.spec_from_file_location("ah7425", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


def test_all_single_edge_perturbations_are_examined():
    assert RESULT["vertices"] == 8
    assert RESULT["edges"] == 18
    assert RESULT["perturbation_scenarios"] + RESULT["excluded_scenario_count"] == 36
    assert RESULT["excluded_scenario_count"] == len(RESULT["excluded_nonpositive_scenarios"])
    assert RESULT["baseline"]["mst_cost"] == 15
    assert RESULT["baseline"]["mst_count"] == 2
    assert RESULT["baseline"]["secondary_minimum"] == 124
    assert len(RESULT["scenarios"]) == RESULT["perturbation_scenarios"]
    assert all(row["new_weight"] > 0 for row in RESULT["scenarios"])
    assert all(row["baseline_weight"] == 1 for row in RESULT["excluded_nonpositive_scenarios"])


def test_every_perturbation_has_a_valid_lexicographic_solution():
    for row in RESULT["scenarios"]:
        assert row["mst_cost"] > 0
        assert row["mst_count"] >= 1
        assert row["secondary_minimizer_count"] >= 1
        assert len(row["selected_trees"]) == row["secondary_minimizer_count"]
        assert len(row["all_secondary_scores"]) == row["mst_count"]
