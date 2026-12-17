#!/usr/bin/env python3
"""AH.7.421: lexicographic selection among minimum spanning trees."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7420", HERE / "verify_stage583cz3ah7_420_mst_cycle_profiles.py"
)
AH420 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH420)


def verify():
    comparison = AH420.verify()
    profiles = comparison["profiles"]
    if comparison["minimum_tree_count"] != 2:
        raise AssertionError("AH.420 must certify exactly two primary MSTs")

    ranked = sorted(
        profiles,
        key=lambda p: (
            p["tree_cost"],
            p["sum_fundamental_cycle_total_moves"],
            p["max_fundamental_cycle_total_moves"],
            tuple(tuple(edge) for edge in p["tree_edges"]),
        ),
    )
    winner, runner_up = ranked
    if winner["tree_cost"] != runner_up["tree_cost"]:
        raise AssertionError("secondary criterion must compare primary MSTs only")
    if winner["sum_fundamental_cycle_total_moves"] >= runner_up["sum_fundamental_cycle_total_moves"]:
        raise AssertionError("secondary criterion did not select a unique tree")

    selected_edges = {tuple(edge) for edge in winner["tree_edges"]}
    return {
        "primary_objective": "minimum sum of Nielsen edge weights",
        "primary_minimum_cost": winner["tree_cost"],
        "primary_minimizers": len(profiles),
        "secondary_objective": "minimum sum of the 11 fundamental-cycle total costs",
        "selected_tree_edges": [list(edge) for edge in winner["tree_edges"]],
        "selected_tree_contains_2_3": (2, 3) in selected_edges,
        "selected_tree_contains_0_1": (0, 1) in selected_edges,
        "selected_secondary_cost": winner["sum_fundamental_cycle_total_moves"],
        "other_mst_secondary_cost": runner_up["sum_fundamental_cycle_total_moves"],
        "secondary_improvement": (
            runner_up["sum_fundamental_cycle_total_moves"]
            - winner["sum_fundamental_cycle_total_moves"]
        ),
        "selected_max_cycle_cost": winner["max_fundamental_cycle_total_moves"],
        "other_max_cycle_cost": runner_up["max_fundamental_cycle_total_moves"],
        "selection_unique_under_secondary_objective": (
            winner["sum_fundamental_cycle_total_moves"]
            < runner_up["sum_fundamental_cycle_total_moves"]
        ),
        "scope": (
            "Lexicographic selection among the two already certified MSTs of "
            "the finite exchange graph. The secondary score is the sum of "
            "fundamental-cycle route-plus-chord costs, not a global Nielsen "
            "minimum in Aut(F5) or a topological invariant."
        ),
    }


if __name__ == "__main__":
    print(verify())
